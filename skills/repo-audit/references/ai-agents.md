<!-- Cópia gerada de guidelines/ai-agents.md por tools/sync_skill_references.py. Não edite aqui. -->

# Agentes de IA, ferramentas e MCP

> Última revisão: 2026-12

Referências: [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/), [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), [OWASP MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html), [MCP Security Best Practices (spec 2026-07-28)](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices).

Vale para quem **constrói** apps com agentes (RAG, tool calling, MCP) e para quem **usa** agentes de código no próprio repositório. Riscos do modelo em si: [`standards/owasp-llm-top10.md`](https://github.com/atalhox/appsec-handbook/blob/main/standards/owasp-llm-top10.md). Riscos de autonomia: [`standards/owasp-agentic-top10.md`](https://github.com/atalhox/appsec-handbook/blob/main/standards/owasp-agentic-top10.md).

**Premissa:** o agente vai, em algum momento, seguir uma instrução maliciosa escondida em conteúdo que ele leu. Projete para que isso cause pouco dano.

## Faça

### Ferramentas e permissões

- **Menor privilégio por ferramenta.** Uma ferramenta "ler pedido" não pode também "cancelar pedido". Prefira várias ferramentas estreitas a uma genérica (`run_sql`, `http_request`, `shell`).
- **Credenciais do usuário, não do serviço.** O agente age com o token *de quem pediu*, com escopo mínimo e expiração curta. Nunca com uma conta de serviço admin compartilhada.
- **Autorização no servidor da ferramenta**, não no prompt. A ferramenta confere se *este* usuário pode fazer *esta* ação em *este* objeto, como qualquer endpoint ([authorization.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/authorization.md)).
- **Confirmação humana** para ações destrutivas, financeiras, de envio externo (e-mail, mensagem, post) ou de mudança de permissão. Mostre exatamente o que será feito, com os parâmetros.
- **Allowlist de destinos de rede.** O agente só acessa domínios aprovados. Bloqueie IPs internos e de metadados (SSRF), inclusive em redirecionamentos.
- **Limites:** número máximo de passos, chamadas de ferramenta, tokens e custo por tarefa. Timeout em cada ferramenta.

### Conteúdo não confiável

- Trate como hostil: páginas web, documentos, e-mails, issues, resultados de ferramentas, descrições de ferramentas MCP e a memória do próprio agente.
- **Separe leitura de ação.** O padrão *dual LLM*: um modelo sem ferramentas lê o conteúdo e devolve só dados estruturados (validados por schema) para o modelo que tem ferramentas.
- **Não deixe o agente exfiltrar** por canais laterais: renderização de imagens/links em Markdown para domínios externos, parâmetros de URL, chamadas a ferramentas de busca com dados sensíveis na query.
- **Memória e RAG:** controle quem escreve na base. Registre a origem de cada item. Aplique autorização *antes* do retrieval, por usuário e tenant.

### Execução de código

- Código gerado pelo agente roda em **sandbox descartável**: container ou microVM sem credenciais, sem acesso à rede interna, com sistema de arquivos restrito, CPU, memória e tempo limitados.
- Nunca execute saída do modelo com `eval`, `exec`, shell ou SQL direto ([input-validation.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/input-validation.md)).

### MCP (Model Context Protocol)

- **Servidores MCP são dependências que executam código.** Avalie como qualquer pacote ([dependencies.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/dependencies.md)): origem, mantenedor, versão fixada, revisão do código para servidores locais.
- **Revise descrições de ferramentas** ao instalar e a cada atualização: elas entram no contexto do modelo e podem carregar instruções (*tool poisoning*). Fixe a versão para que mudem só quando você aceitar.
- **Servidores locais:** prefira o transporte `stdio`. Se usar HTTP local, exija token de autorização e não escute em `0.0.0.0`. Rode em sandbox com acesso só às pastas necessárias.
- **Servidores remotos (você é o servidor):**
  - Valide que o token foi emitido **para o seu servidor** (claim `aud`). A spec proíbe *token passthrough*: nunca repasse ao serviço de terceiros o token recebido do cliente.
  - Proxy OAuth para terceiros exige **consentimento por cliente** antes de redirecionar, `redirect_uri` com correspondência exata e `state` de uso único (evita *confused deputy*).
  - Um identificador de estado (carrinho, workflow) **não é autenticação**: gere com CSPRNG e vincule ao usuário do token.
  - Escopos mínimos e incrementais. Não publique todos os escopos possíveis nem use escopos curinga.
- **Clientes MCP:** aceite só URLs `https` (ou `http` em loopback durante desenvolvimento) vindas do servidor, bloqueie IPs privados nas buscas de metadados OAuth e nunca abra URLs via shell.

### Observabilidade

- Registre cada chamada de ferramenta: usuário, agente, ferramenta, parâmetros (com redação de dados sensíveis), resultado e aprovação humana, quando houver ([logging-monitoring.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/logging-monitoring.md)).
- Alerta para padrões anômalos: muitas chamadas em sequência, acesso a recursos de outros usuários, destinos de rede novos.

## Nunca faça

- Colocar segredos, chaves ou regras de autorização no system prompt (assuma que ele vaza).
- Dar ao agente uma ferramenta de shell, SQL ou HTTP genérica com credenciais de produção.
- Deixar conteúdo lido (e-mail, página, issue) disparar ação sensível sem confirmação.
- Instalar servidor MCP por "um clique" sem ver o comando exato que será executado.
- Confiar em filtro de prompt ou em "instruções de segurança" no prompt como único controle.

## Exemplo: ferramenta com escopo e confirmação (TypeScript)

```ts
import { z } from "zod";

const RefundInput = z.object({
  orderId: z.string().uuid(),
  amountCents: z.number().int().positive().max(50_000), // teto de negócio
}).strict();

export const refundTool = {
  name: "refund_order",
  description: "Estorna um pedido do próprio usuário. Exige confirmação.",
  inputSchema: RefundInput,
  requiresHumanApproval: true, // o host mostra os parâmetros e pede "Confirmar"
  async run(rawInput: unknown, ctx: { user: { id: string; tenantId: string } }) {
    const input = RefundInput.parse(rawInput);              // saída do modelo = entrada não confiável
    const order = await orders.findFirst({                    // autorização por objeto, no servidor
      where: { id: input.orderId, tenantId: ctx.user.tenantId, customerId: ctx.user.id },
    });
    if (!order || input.amountCents > order.totalCents) throw new Error("Pedido não encontrado");
    await audit.log({ event: "agent.tool.refund", userId: ctx.user.id, orderId: order.id });
    return payments.refund(order.id, input.amountCents, { idempotencyKey: `refund:${order.id}` });
  },
};

declare const orders: { findFirst(q: object): Promise<{ id: string; totalCents: number } | null> };
declare const payments: { refund(id: string, cents: number, o: { idempotencyKey: string }): Promise<unknown> };
declare const audit: { log(e: object): Promise<void> };
```

## Exemplo: validar o público do token num servidor MCP (Python)

```python
import jwt  # pip install pyjwt[crypto]

jwks = jwt.PyJWKClient("https://auth.example.com/.well-known/jwks.json")

def verify_access_token(token: str) -> dict:
    key = jwks.get_signing_key_from_jwt(token).key
    return jwt.decode(
        token,
        key,
        algorithms=["ES256", "RS256"],              # allowlist fixa, nunca do header
        audience="https://mcp.example.com",          # emitido PARA este servidor
        issuer="https://auth.example.com",
        options={"require": ["exp", "iat", "aud", "iss", "sub"]},
    )
# Nunca repasse `token` a outra API. Para chamar terceiros, obtenha um token próprio
# (client credentials ou token exchange, RFC 8693) com escopo mínimo.
```
