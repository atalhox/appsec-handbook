<!-- Cópia gerada de checklists/new-project.md por tools/sync_skill_references.py. Não edite aqui. -->

# Checklist: novo projeto

> Última revisão: 2026-12

Use ao criar um repositório ou serviço. Marque o que se aplica e justifique o que for pulado.

## Repositório

- [ ] `AGENTS.md` (ou `CLAUDE.md`) referenciando este handbook.
- [ ] `SECURITY.md` com canal de reporte ([modelo](https://github.com/atalhox/appsec-handbook/blob/main/SECURITY.md)).
- [ ] `.gitignore` cobrindo `.env`, chaves e builds. `.env.example` sem valores reais.
- [ ] Branch protection/ruleset na `main`: PR, revisão e status checks obrigatórios.
- [ ] Secret scanning + push protection + Dependabot alerts ativados.
- [ ] Pre-commit com gitleaks ([config](https://github.com/atalhox/appsec-handbook/blob/main/configs/pre-commit)).
- [ ] Workflow de segurança no CI ([security.yml](https://github.com/atalhox/appsec-handbook/blob/main/configs/ci/security.yml)) e [dependabot.yml](https://github.com/atalhox/appsec-handbook/blob/main/configs/ci/dependabot.yml).
- [ ] `CODEOWNERS` para pastas sensíveis (auth, infra, CI).

## Design

- [ ] Threat model inicial ([template](https://github.com/atalhox/appsec-handbook/blob/main/templates/threat-model.md)).
- [ ] Dados classificados e base legal definida ([data-privacy](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/data-privacy.md)).
- [ ] Nível ASVS alvo definido (L1, L2 ou L3).

## Aplicação

- [ ] Autenticação por provedor/biblioteca consolidada, com MFA disponível.
- [ ] Modelo de autorização centralizado, negando por padrão.
- [ ] Validação de entrada com schema em todas as bordas.
- [ ] ORM/queries parametrizadas.
- [ ] Headers de segurança e CSP ([configs](https://github.com/atalhox/appsec-handbook/blob/main/configs/http-headers)).
- [ ] Rate limit em autenticação e endpoints caros.
- [ ] Logs estruturados com redação de campos sensíveis.
- [ ] Erros genéricos para o usuário e falha fechada ([error-handling](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/error-handling.md)).
- [ ] Testes de autorização (usuário B → recurso de A) desde o primeiro endpoint ([security-testing](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/security-testing.md)).
- [ ] Webhooks recebidos com verificação de assinatura ([api-security](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/api-security.md)).
- [ ] Se houver agentes/LLM: ferramentas com escopo mínimo e confirmação humana ([ai-agents](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/ai-agents.md)).

## Infra

- [ ] Segredos em gerenciador. CI → nuvem via OIDC.
- [ ] Container não-root, imagem mínima e fixada ([docker](https://github.com/atalhox/appsec-handbook/blob/main/configs/docker)).
- [ ] TLS em todo lugar, inclusive no banco.
- [ ] Backups criptografados e com restauração testada.
- [ ] Ambientes separados (dev, staging, prod) com contas/projetos distintos.
- [ ] Monitoramento e alertas de eventos de segurança.
- [ ] Storage privado por padrão, IMDSv2, logs de auditoria da nuvem ligados ([cloud-iac](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/cloud-iac.md)).

## Processo

- [ ] Prazos de correção de vulnerabilidades definidos e publicados ([vulnerability-management](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/vulnerability-management.md)).
- [ ] Dono dos alertas do Dependabot, do secret scanning e do CodeQL.
- [ ] Workflow `validate`/`security` como status check obrigatório na `main`.
