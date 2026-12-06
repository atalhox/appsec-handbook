<!-- Cópia gerada de guidelines/authorization.md por tools/sync_skill_references.py. Não edite aqui. -->

# Autorização

> Última revisão: 2026-12

Referências: [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP IDOR Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html).

Broken Access Control é o risco nº 1 do OWASP Top 10. Scanners raramente o encontram: ele precisa estar no design e nos testes.

## Faça

- **Negue por padrão.** Uma rota nova sem regra explícita deve retornar 403.
- **Cheque no servidor, em toda requisição.** Esconder botões no front-end não é controle.
- **Cheque por objeto:** não basta estar logado, é preciso poder acessar *este* registro. Filtre a query pelo dono ou tenant.
- **Cheque por campo:** use DTOs/serializers com allowlist na entrada (evita mass assignment) e na saída (evita vazamento).
- **Centralize** as regras em um módulo ou policy engine (CASL, Casbin, OPA/Cedar, Oso), em vez de `if` espalhados.
- **Multi-tenant:** todo acesso a dados carrega o `tenant_id` vindo da sessão, nunca do corpo da requisição. Considere Row-Level Security no Postgres.
- **Menor privilégio** também para serviços: o usuário do banco da aplicação não é dono do schema, e roles de nuvem têm escopo mínimo.
- **Ações sensíveis** (mudar e-mail, senha, permissões, dados de pagamento) pedem reautenticação ou MFA.
- **Teste:** para cada endpoint, crie um teste em que o usuário B tenta acessar um recurso do usuário A e espera 403/404.

## Nunca faça

- Confiar em `userId`, `role`, `tenantId` ou `isAdmin` vindos do cliente (corpo, query, header ou claims não verificadas).
- Usar IDs sequenciais achando que isso é segurança. UUIDs ajudam, mas não substituem a checagem.
- Retornar o objeto completo do banco na resposta da API.
- Falhar aberto: se o serviço de autorização cair, a resposta é negar.

## Exemplo: policy centralizada (TypeScript)

```ts
type Action = "read" | "update" | "delete";

export function can(user: User, action: Action, doc: Document): boolean {
  if (doc.tenantId !== user.tenantId) return false;           // isolamento
  if (user.role === "admin") return true;
  if (action === "read") return doc.ownerId === user.id || doc.sharedWith.includes(user.id);
  return doc.ownerId === user.id;
}

// No handler
const doc = await repo.findById(req.params.id);
if (!doc || !can(req.user, "update", doc)) return res.sendStatus(404);
```

## Exemplo: Row-Level Security (Postgres)

```sql
ALTER TABLE documents ENABLE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON documents
  USING (tenant_id = current_setting('app.tenant_id')::uuid);
-- Na aplicação, por transação: SET LOCAL app.tenant_id = '<tenant da sessão>';
```
