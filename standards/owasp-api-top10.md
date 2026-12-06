# OWASP API Security Top 10 (2023)

> Última revisão: 2026-12

Fonte: <https://owasp.org/API-Security/editions/2023/en/0x11-t10/>

| # | Risco | Como prevenir |
|---|---|---|
| API1 | **Broken Object Level Authorization (BOLA)** | Checar em todo endpoint se o usuário pode acessar *aquele* ID. Preferir IDs não sequenciais (UUID), sem confiar nisso como controle. |
| API2 | **Broken Authentication** | Provedor consolidado, rate limit em login e reset, tokens com expiração, validar `aud`, `iss`, `exp` e o algoritmo do JWT. |
| API3 | **Broken Object Property Level Authorization** | Não retornar o objeto inteiro: use DTOs/serializers com allowlist de campos. Bloquear mass assignment (`role`, `isAdmin`). |
| API4 | **Unrestricted Resource Consumption** | Rate limit, paginação com limite máximo, timeouts, limite de tamanho de payload e de profundidade/complexidade no GraphQL. |
| API5 | **Broken Function Level Authorization** | Rotas administrativas com checagem de papel no servidor. Negar por padrão. |
| API6 | **Unrestricted Access to Sensitive Business Flows** | Identificar fluxos abusáveis (compra, cadastro, cupom) e proteger com rate limit, detecção de bots e CAPTCHA. |
| API7 | **Server Side Request Forgery (SSRF)** | Allowlist de destinos. Bloquear IPs privados, `169.254.169.254` e redirecionamentos. Isolar a rede de saída. |
| API8 | **Security Misconfiguration** | CORS restrito, headers, TLS, erros genéricos, métodos HTTP desnecessários desabilitados. |
| API9 | **Improper Inventory Management** | Inventário de APIs e versões. Desligar versões antigas e endpoints de debug ou staging expostos. |
| API10 | **Unsafe Consumption of APIs** | Validar e sanitizar respostas de APIs de terceiros como se fossem entrada de usuário. Timeouts e TLS. |

## Exemplo: BOLA (Express + Prisma)

```ts
// ❌ Qualquer usuário logado lê qualquer pedido
app.get("/orders/:id", auth, async (req, res) => {
  res.json(await prisma.order.findUnique({ where: { id: req.params.id } }));
});

// ✅ Filtra pelo dono e retorna só os campos permitidos
app.get("/orders/:id", auth, async (req, res) => {
  const order = await prisma.order.findFirst({
    where: { id: req.params.id, userId: req.user.id },
    select: { id: true, status: true, total: true, createdAt: true },
  });
  if (!order) return res.sendStatus(404); // 404 para não revelar se existe
  res.json(order);
});
```
