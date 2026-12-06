<!-- Cópia gerada de guidelines/input-validation.md por tools/sync_skill_references.py. Não edite aqui. -->

# Validação de entrada e prevenção de injeção

> Última revisão: 2026-12

Referências: [Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), [SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), [File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), [CWE-22](https://cwe.mitre.org/data/definitions/22.html), [CWE-409](https://cwe.mitre.org/data/definitions/409.html).

**Entrada externa** é tudo que vem de fora: corpo, query, headers, cookies, arquivos, webhooks, respostas de APIs de terceiros, mensagens de fila e saída de LLM.

## 1. Valide com schema, no servidor

```ts
import { z } from "zod";
const CreateUser = z.object({
  email: z.string().email().max(254),
  name: z.string().min(1).max(100),
  age: z.number().int().min(13).max(130).optional(),
}).strict(); // rejeita campos extras (mass assignment)

const input = CreateUser.parse(req.body);
```

```python
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class CreateUser(BaseModel):
    model_config = ConfigDict(extra="forbid")
    email: EmailStr
    name: str = Field(min_length=1, max_length=100)
```

Prefira **allowlist** (o que é permitido) a blocklist (o que é proibido).

## 2. SQL e NoSQL: parametrize

```ts
// ❌
db.query(`SELECT * FROM users WHERE email = '${email}'`);
// ✅
db.query("SELECT * FROM users WHERE email = $1", [email]);
```

```go
// ❌ fmt.Sprintf("SELECT id FROM users WHERE email = '%s'", email)
// ✅ database/sql com placeholder
row := db.QueryRowContext(ctx, "SELECT id FROM users WHERE email = $1", email)
```

```java
// ❌ stmt.executeQuery("SELECT id FROM users WHERE email = '" + email + "'");
// ✅ PreparedStatement
try (PreparedStatement ps = conn.prepareStatement("SELECT id FROM users WHERE email = ?")) {
    ps.setString(1, email);
    try (ResultSet rs = ps.executeQuery()) { /* ... */ }
}
```

- Nomes de coluna e ordenação dinâmicos: mapeie para uma allowlist (`{ name: "name", date: "created_at" }`).
- MongoDB: rejeite objetos onde se espera string (`{ "$ne": null }`). O schema resolve isso.
- Raw queries do ORM (`$queryRawUnsafe`, `.raw()`, `extra()`) exigem revisão.

## 3. XSS: escape por contexto

- Use o escape automático do framework (React, Vue, Angular, Jinja2 com autoescape).
- Evite `dangerouslySetInnerHTML`, `v-html`, `innerHTML` e `document.write`. Se precisar de HTML do usuário, use `DOMPurify.sanitize()`.
- Valide URLs em `href`/`src`: aceite apenas `https:` (bloqueia `javascript:`).
- CSP como segunda camada: [`configs/http-headers/`](https://github.com/atalhox/appsec-handbook/blob/main/configs/http-headers).

## 4. Comandos de SO

```python
# ❌
os.system(f"convert {filename} out.png")
# ✅
subprocess.run(["convert", "--", filename, "out.png"], check=True, timeout=30)
```

```go
// ✅ exec.CommandContext não passa por shell; "--" impede que o nome vire opção
cmd := exec.CommandContext(ctx, "convert", "--", filename, "out.png")
```

```java
// ✅ ProcessBuilder com lista de argumentos (nunca Runtime.exec(String) com concatenação)
Process p = new ProcessBuilder("convert", "--", filename, "out.png").start();
```

Melhor ainda: use uma biblioteca em vez de chamar o binário.

## 5. Path traversal

```ts
import path from "node:path";
const base = path.resolve("/srv/uploads");
const target = path.resolve(base, userPath);
if (!target.startsWith(base + path.sep)) throw new Error("caminho inválido");
```

```go
// Go 1.24+: os.Root confina todas as operações ao diretório, inclusive symlinks
root, err := os.OpenRoot("/srv/uploads")
if err != nil { return err }
defer root.Close()
f, err := root.Open(userPath) // erro se userPath sair do diretório
```

## 6. SSRF (o servidor busca uma URL do usuário)

- Allowlist de hosts sempre que possível.
- Resolva o DNS e bloqueie IPs privados, loopback, link-local (`169.254.0.0/16`, incluindo `169.254.169.254`) e IPv6 equivalentes. **Conecte no IP validado** para evitar DNS rebinding.
- Desabilite redirecionamentos ou valide cada salto.
- Na nuvem: IMDSv2 obrigatório (AWS) e egress restrito na rede.
- Confira também URLs com **IP literal** (`https://169.254.169.254/`): o Node não chama o `lookup` para elas.
- Só `https:` na porta padrão, sem usuário e senha na URL, com timeout e limite de tamanho da resposta.

Exemplo completo em Node, sem dependências (checado no CI: [`examples/ssrf-safe-fetch.ts`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/examples/ssrf-safe-fetch.ts)):

```ts
// SSRF: busca uma URL fornecida pelo usuário sem alcançar a rede interna.
// Sem dependências externas (Node 20+). Usado em guidelines/input-validation.md, seção 6.
import { lookup as dnsLookup, type LookupAddress } from "node:dns";
import https from "node:https";
import { BlockList, isIP, type LookupFunction } from "node:net";

// Faixas que nunca devem ser alcançadas a partir de uma URL do usuário.
const blocked = new BlockList();
for (const [net, prefix] of [
  ["0.0.0.0", 8], ["10.0.0.0", 8], ["100.64.0.0", 10], ["127.0.0.0", 8],
  ["169.254.0.0", 16], // link-local, inclui o metadata da nuvem (169.254.169.254)
  ["172.16.0.0", 12], ["192.0.0.0", 24], ["192.168.0.0", 16], ["198.18.0.0", 15],
  ["224.0.0.0", 4], ["240.0.0.0", 4],
] as const) blocked.addSubnet(net, prefix, "ipv4");
for (const [net, prefix] of [
  // IPv4 mapeado (::ffff:127.0.0.1) não precisa de regra: o BlockList o confere contra as faixas IPv4.
  ["::", 128], ["::1", 128],
  ["64:ff9b::", 96], ["fc00::", 7], ["fe80::", 10], ["ff00::", 8],
] as const) blocked.addSubnet(net, prefix, "ipv6");

// Allowlist de hosts: use sempre que o caso de uso permitir. Vazia = qualquer host público.
const ALLOWED_HOSTS = new Set<string>([]);
const MAX_BYTES = 5 * 1024 * 1024;

function isBlockedIp(ip: string): boolean {
  const family = isIP(ip);
  return family !== 0 && blocked.check(ip, family === 6 ? "ipv6" : "ipv4");
}

// O mesmo lookup valida o IP e é usado para conectar: não há janela para DNS rebinding.
const safeLookup: LookupFunction = (hostname, options, callback) => {
  dnsLookup(hostname, { ...options, all: true }, (err, addresses: LookupAddress[]) => {
    if (err) return callback(err, "", 0);
    const bad = addresses.length === 0 ||
      addresses.some((a) => isBlockedIp(a.address));
    if (bad) return callback(Object.assign(new Error("destino bloqueado"), { code: "EBLOCKED" }), "", 0);
    if (options.all) return callback(null, addresses);
    return callback(null, addresses[0].address, addresses[0].family);
  });
};

export function fetchUserUrl(rawUrl: string): Promise<Buffer> {
  const url = new URL(rawUrl); // lança erro em URL malformada
  if (url.protocol !== "https:" || (url.port !== "" && url.port !== "443") || url.username || url.password) {
    return Promise.reject(new Error("URL não permitida"));
  }
  // IP literal (https://169.254.169.254/) não passa pelo lookup: confira aqui.
  // O parser de URL já normaliza formas como 0x7f000001 e 2130706433 para 127.0.0.1.
  if (isBlockedIp(url.hostname.replace(/^\[|\]$/g, ""))) {
    return Promise.reject(new Error("destino bloqueado"));
  }
  if (ALLOWED_HOSTS.size > 0 && !ALLOWED_HOSTS.has(url.hostname)) {
    return Promise.reject(new Error("host não permitido"));
  }
  return new Promise((resolve, reject) => {
    const req = https.get(url, { lookup: safeLookup, timeout: 5_000 }, (res) => {
      // https.get não segue redirecionamentos; não siga sem validar o novo destino.
      if (res.statusCode !== 200) {
        res.resume();
        return reject(new Error(`resposta ${res.statusCode}`));
      }
      const chunks: Buffer[] = [];
      let size = 0;
      res.on("data", (chunk: Buffer) => {
        size += chunk.length;
        if (size > MAX_BYTES) req.destroy(new Error("resposta grande demais"));
        else chunks.push(chunk);
      });
      res.on("end", () => resolve(Buffer.concat(chunks)));
      res.on("error", reject);
    });
    req.on("timeout", () => req.destroy(new Error("timeout")));
    req.on("error", reject);
  });
}
```

> Em Python, o mesmo princípio: resolva com `socket.getaddrinfo`, valide cada endereço com `ipaddress` (`is_private`, `is_loopback`, `is_link_local`, `is_reserved`, `is_multicast`) e conecte no IP validado, mandando o nome original no header `Host` e no SNI.

## 7. Upload de arquivos

- Limite de tamanho no proxy e na aplicação.
- Valide o tipo pelo conteúdo (magic bytes), não pela extensão nem pelo `Content-Type`.
- Gere o nome no servidor (UUID). Guarde fora da raiz pública ou em bucket privado com URL assinada.
- Sirva com `Content-Disposition: attachment` e `X-Content-Type-Options: nosniff`.
- Imagens: reprocesse (remove metadados e payloads). Arquivos de risco: antivírus.

### Arquivos compactados (Zip Slip e zip bomb)

Uma entrada chamada `../../app/config.py` dentro de um `.zip` ou `.tar` grava fora do diretório de destino (Zip Slip, CWE-22). Um arquivo pequeno que descompacta em gigabytes derruba o servidor (zip bomb, CWE-409).

- Confira, para **cada entrada**, que o caminho final continua dentro do destino. Recuse links simbólicos e caminhos absolutos.
- Limite o número de entradas e o tamanho total descompactado **antes** de extrair.
- Extraia num diretório temporário e só mova o que for validado.

```python
import tarfile
import zipfile
from pathlib import Path

MAX_FILES = 10_000
MAX_TOTAL_BYTES = 200 * 1024 * 1024


def safe_extract_zip(src: str, dest: str) -> None:
    base = Path(dest).resolve()
    with zipfile.ZipFile(src) as zf:
        infos = zf.infolist()
        # file_size é o tamanho declarado; o zipfile não descompacta além dele
        if len(infos) > MAX_FILES or sum(i.file_size for i in infos) > MAX_TOTAL_BYTES:
            raise ValueError("arquivo compactado grande demais")
        for info in infos:
            if not (base / info.filename).resolve().is_relative_to(base):
                raise ValueError(f"entrada fora do destino: {info.filename!r}")
        zf.extractall(base)


def safe_extract_tar(src: str, dest: str) -> None:
    with tarfile.open(src) as tf:
        members = tf.getmembers()
        if len(members) > MAX_FILES or sum(m.size for m in members) > MAX_TOTAL_BYTES:
            raise ValueError("arquivo compactado grande demais")
        # filtro "data" (Python 3.12+, padrão no 3.14): recusa caminhos absolutos, "..",
        # links que saem do destino e arquivos de dispositivo
        tf.extractall(dest, filter="data")
```

Em Node, com bibliotecas como `yauzl` ou `tar`, aplique a mesma checagem de `path.resolve` da seção 5 a cada entrada antes de gravar.

## 8. Desserialização e parsing

- Nunca use `pickle`, `marshal`, `yaml.load` (sem `SafeLoader`), Java `ObjectInputStream` ou `unserialize` do PHP com dados externos. Use JSON + schema.
- XML: desabilite entidades externas (XXE). Em Python, use `defusedxml`.
- Templates: nunca monte o template com entrada do usuário (SSTI). Passe a entrada como variável.

## 9. Redirecionamentos

Redirecione só para caminhos relativos ou para uma allowlist de domínios (evita open redirect, usado em phishing e no roubo de tokens OAuth).

## 10. ReDoS e prototype pollution

- **ReDoS (CWE-1333):** expressões regulares com quantificadores aninhados (`(a+)+`, `(.*)*`) podem levar segundos ou minutos numa entrada maliciosa. Limite o tamanho da entrada **antes** da regex, evite construir regex com entrada do usuário (ou escape com uma função própria do runtime) e prefira motores sem backtracking (RE2, `re2`/`google-re2` em Python, `regexp` do Go).
- **Prototype pollution (CWE-1321, JavaScript):** um JSON com `"__proto__"` ou `"constructor"` mesclado num objeto pode alterar todos os objetos da aplicação. Valide com schema estrito (`.strict()` no Zod), use `Map` ou `Object.create(null)` para dicionários com chaves do usuário e evite funções de *deep merge* caseiras.

```ts
// ❌ merge recursivo de entrada do usuário
deepMerge(config, req.body); // {"__proto__": {"isAdmin": true}}

// ✅ só os campos esperados, sem herança de protótipo
const prefs = Prefs.parse(req.body);                 // schema estrito
const byKey = new Map<string, string>(Object.entries(prefs.labels));
```
