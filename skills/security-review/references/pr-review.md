<!-- Cópia gerada de checklists/pr-review.md por tools/sync_skill_references.py. Não edite aqui. -->

# Checklist: revisão de PR (segurança)

> Última revisão: 2026-12

Nem todo PR precisa de tudo. Foque nas seções que o diff toca. Para revisão assistida por IA, use [`skills/security-review`](https://github.com/atalhox/appsec-handbook/blob/main/skills/security-review/SKILL.md).

## Gatilhos de atenção extra

O PR mexe em autenticação, autorização, criptografia, pagamentos, upload, parsing, SQL raw, chamadas de rede para URLs dinâmicas, CI/CD, Dockerfile/IaC, novas dependências ou integrações com LLM? → revisão de segurança dedicada.

## Entrada e saída

- [ ] Toda entrada nova é validada no servidor com schema e allowlist.
- [ ] Nada de SQL, comando de SO, caminho de arquivo ou template montado com string concatenada.
- [ ] Saída para HTML usa escape automático. Nenhum `innerHTML`/`dangerouslySetInnerHTML` sem sanitização.
- [ ] URLs buscadas pelo servidor passam por allowlist (SSRF).
- [ ] Redirecionamentos só para destinos permitidos.
- [ ] Webhooks: assinatura verificada sobre o corpo bruto, em tempo constante, com janela de tempo e idempotência ([api-security](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/api-security.md)).
- [ ] GraphQL: limite de profundidade/custo e autorização nos resolvers.

## Acesso

- [ ] Endpoints novos exigem autenticação (ou são públicos de forma intencional e documentada).
- [ ] Checagem de autorização **por objeto** (o usuário pode acessar *este* recurso?).
- [ ] Nenhum `userId`, `role` ou `tenantId` vindo do cliente é confiado.
- [ ] Respostas retornam só os campos necessários.
- [ ] Existe teste de acesso negado (usuário B → recurso de A).

## Segredos e dados

- [ ] Nenhum segredo no diff (chaves, tokens, senhas, `.env`).
- [ ] Nenhuma variável `NEXT_PUBLIC_`/`VITE_` com valor sensível.
- [ ] Logs novos não incluem dados sensíveis.
- [ ] Dados pessoais novos têm finalidade e retenção definidas.

## Dependências e infra

- [ ] Dependências novas são necessárias, mantidas e com nome conferido.
- [ ] Lockfile atualizado junto.
- [ ] Actions fixadas por SHA, `permissions:` mínimas, sem `${{ github.event.* }}` em `run:`.
- [ ] Container continua não-root. Nenhuma porta ou permissão nova sem justificativa.

## Erros

- [ ] Caminhos de erro falham fechados ([error-handling](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/error-handling.md)).
- [ ] Nenhum stack trace ou detalhe interno exposto ao usuário.

## LLM (se aplicável)

- [ ] Saída do modelo tratada como não confiável.
- [ ] Ferramentas do agente com escopo mínimo; ações sensíveis pedem confirmação.
- [ ] Nada de segredos ou dados de outros usuários no prompt/contexto.
- [ ] Servidor MCP: valida `aud` do token, não repassa o token do cliente, escopos mínimos ([ai-agents](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/ai-agents.md)).
- [ ] Código gerado pelo modelo só roda em sandbox.
