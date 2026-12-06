<!-- Cópia gerada de guidelines/input-validation.md por tools/sync_skill_references.py. Não edite aqui. -->

# Validação de entrada e prevenção de injeção

> Última revisão: 2026-12

Referências: [Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), [SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), [File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html).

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

## 7. Upload de arquivos

- Limite de tamanho no proxy e na aplicação.
- Valide o tipo pelo conteúdo (magic bytes), não pela extensão nem pelo `Content-Type`.
- Gere o nome no servidor (UUID). Guarde fora da raiz pública ou em bucket privado com URL assinada.
- Sirva com `Content-Disposition: attachment` e `X-Content-Type-Options: nosniff`.
- Imagens: reprocesse (remove metadados e payloads). Arquivos de risco: antivírus.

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
