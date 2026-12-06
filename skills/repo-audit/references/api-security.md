<!-- Cópia gerada de guidelines/api-security.md por tools/sync_skill_references.py. Não edite aqui. -->

# Segurança de APIs: REST, GraphQL e webhooks

> Última revisão: 2026-12

Referências: [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/), [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), [OWASP GraphQL Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html), [OWASP Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), [OWASP ASVS 5.0 V4](https://owasp.org/www-project-application-security-verification-standard/), [CWE-362](https://cwe.mitre.org/data/definitions/362.html).

Autorização (BOLA/IDOR) está em [authorization.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/authorization.md); validação de entrada, em [input-validation.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/input-validation.md). Este guia cobre o que é específico de APIs.

## Faça

### Todas as APIs

- **Inventário:** toda API e versão publicada está listada, com dono, dados tratados e se é pública. Spec OpenAPI/GraphQL schema versionada no repositório. Versões antigas têm data de desligamento (API9).
- **Autenticação explícita** em todo endpoint. Endpoints públicos são marcados como tal no código e na spec.
- **Respostas mínimas:** DTO/serializer com allowlist de campos. Nunca devolva o objeto do banco (API3).
- **Limites de consumo** (API4): rate limit por usuário/token e por IP, paginação com tamanho máximo (ex.: 100), limite de payload, timeouts. Devolva `429` com `Retry-After`.
- **Fluxos de negócio abusáveis** (API6): cadastro, cupom, compra, envio de SMS/e-mail têm limites próprios e detecção de automação.
- **Idempotência** em operações que movem dinheiro ou criam recursos: aceite um `Idempotency-Key` e guarde o resultado pela janela de retry.
- **`Content-Type` correto** em toda resposta e rejeição de tipos inesperados na entrada (`415`) (ASVS 4.1.1).
- **Métodos HTTP:** só os suportados; `TRACE` desligado; nada sensível em `GET` (ASVS 3.5.3, 13.4.4).
- **Consumo de APIs de terceiros** (API10): valide a resposta com schema, use TLS com verificação, timeout e não siga redirecionamentos por padrão.

### GraphQL

- **Limite de profundidade, quantidade e custo** de queries, ou allowlist de queries persistidas em produção (ASVS 4.3.1).
- **Introspecção desligada** em produção, salvo API pública documentada (ASVS 4.3.2).
- **Autorização no resolver** (ou na camada de dados), não só na query raiz: cada campo e cada nó retornado por ID passa pela checagem.
- **Batching e aliases** contam no rate limit (um request com 1.000 aliases de `login` é um ataque de força bruta).
- Mensagens de erro sem sugestões de campos (`Did you mean...`) em produção.

### Webhooks que você recebe

- **Verifique a assinatura HMAC sobre o corpo bruto**, antes de qualquer parsing. Reserializar o JSON quebra a assinatura.
- **Compare em tempo constante** (`crypto.timingSafeEqual`, `hmac.compare_digest`, `MessageDigest.isEqual`).
- **Janela de tempo:** rejeite entregas com timestamp assinado fora de uma tolerância curta (ex.: 5 minutos) e guarde IDs de eventos já vistos pelo menos pelo dobro da janela (anti-replay).
- **Idempotência:** persista o ID do evento processado; duplicatas autenticadas recebem `200` sem repetir efeitos.
- **Não confie na ordem nem no conteúdo** para decisões críticas: se o evento diz "pagamento aprovado", confirme na API do provedor.
- Responda rápido (`2xx`) e processe de forma assíncrona numa fila.
- Segredo do webhook por integração, no gerenciador de segredos, com rotação.

### Webhooks que você envia

- Aceite só URLs `https://`, resolva o DNS e bloqueie IPs privados, loopback, link-local e de metadados. Conecte no IP validado (DNS rebinding). Sem redirecionamentos (SSRF).
- Workers de entrega em rede isolada, sem acesso a serviços internos.
- Assine cada entrega com timestamp e ID de evento no conteúdo assinado.

### Condições de corrida (TOCTOU)

Duas requisições simultâneas passam pela mesma checagem antes de qualquer uma gravar: o cupom de uso único é usado 20 vezes, o saldo fica negativo, o estoque vende mais do que tem (CWE-362, CWE-367). Rate limit não resolve: 20 requisições paralelas cabem em qualquer limite.

- **Checagem e escrita na mesma operação atômica:** `UPDATE ... WHERE saldo >= :valor` e confira o número de linhas afetadas. Não leia, decida e grave em passos separados.
- **Restrição no banco** para o que é único: `UNIQUE (cupom_id, usuario_id)`, `CHECK (saldo >= 0)`. O banco é a última linha de defesa.
- Quando a lógica não cabe numa instrução: transação com `SELECT ... FOR UPDATE` (trava a linha) ou isolamento `SERIALIZABLE` com retry.
- Locks distribuídos (Redis) só com expiração e token de dono. Prefira a restrição no banco.
- **Teste com concorrência:** dispare N requisições em paralelo (`Promise.all`, `asyncio.gather`) e confira que só uma teve efeito.

```ts
// ❌ lê, decide e grava em passos separados: requisições paralelas passam todas pela checagem
const { balance } = await db.one("SELECT balance FROM wallets WHERE user_id = $1", [userId]);
if (balance < amount) throw new Error("saldo insuficiente");
await db.none("UPDATE wallets SET balance = balance - $1 WHERE user_id = $2", [amount, userId]);

// ✅ a condição faz parte da escrita: o banco serializa as atualizações da linha
const result = await db.result(
  "UPDATE wallets SET balance = balance - $1 WHERE user_id = $2 AND balance >= $1",
  [amount, userId],
);
if (result.rowCount !== 1) throw new Error("saldo insuficiente");
```

## Nunca faça

- Expor endpoints de debug, `/actuator`, `/metrics`, Swagger/GraphiQL ou versões antigas em produção sem autenticação.
- Aceitar paginação sem limite (`?limit=1000000`).
- Validar webhook comparando assinatura com `==` ou verificando depois de parsear o JSON.
- Usar o ID sequencial do objeto como única "proteção" de acesso.
- Validar um limite (saldo, estoque, uso único) com um `SELECT` e gravar depois em outra instrução, sem trava nem restrição no banco.
- Confiar em `X-Forwarded-For` sem configurar quais proxies são confiáveis (ASVS 4.1.3).

## Exemplo: receber webhook com HMAC, janela de tempo e anti-replay (Express)

```ts
import express from "express";
import { createHmac, timingSafeEqual } from "node:crypto";

const router = express.Router();
const SECRET = process.env.WEBHOOK_SECRET!;
const TOLERANCE_S = 300;

// express.raw: precisamos dos bytes exatos que foram assinados
router.post("/webhooks/provider", express.raw({ type: "application/json", limit: "256kb" }), async (req, res) => {
  const ts = Number(req.get("x-signature-timestamp"));
  const sig = req.get("x-signature") ?? "";
  const eventId = req.get("x-event-id") ?? "";
  if (!Number.isFinite(ts) || Math.abs(Date.now() / 1000 - ts) > TOLERANCE_S || !eventId) return res.sendStatus(401);

  const expected = createHmac("sha256", SECRET).update(`${ts}.${eventId}.`).update(req.body).digest("hex");
  const a = Buffer.from(sig, "hex");
  const b = Buffer.from(expected, "hex");
  if (a.length !== b.length || !timingSafeEqual(a, b)) return res.sendStatus(401);

  // Idempotência: INSERT ... ON CONFLICT DO NOTHING; se já existia, é duplicata
  const isNew = await processedEvents.insertIfAbsent(eventId);
  if (isNew) await queue.publish("provider-events", req.body); // processa fora da requisição
  return res.sendStatus(200);
});

declare const processedEvents: { insertIfAbsent(id: string): Promise<boolean> };
declare const queue: { publish(topic: string, body: Buffer): Promise<void> };
export default router;
```

> O formato exato (nomes de headers, o que entra no conteúdo assinado) é do provedor. Siga a documentação dele; o que não muda é: corpo bruto, tempo constante, janela de tempo e idempotência.

## Exemplo: limites no GraphQL (Apollo Server)

```ts
import { ApolloServer } from "@apollo/server";
import depthLimit from "graphql-depth-limit";

const server = new ApolloServer({
  typeDefs,
  resolvers,
  introspection: process.env.NODE_ENV === "development", // falhe fechado: variável ausente = desligado
  validationRules: [depthLimit(8)],
  // Em produção, prefira queries persistidas (allowlist) e análise de custo.
});

declare const typeDefs: string;
declare const resolvers: object;
```
