# Checklist: novo projeto

Use ao criar um repositório ou serviço. Marque o que se aplica e justifique o que for pulado.

## Repositório
- [ ] `AGENTS.md` (ou `CLAUDE.md`) referenciando este handbook.
- [ ] `SECURITY.md` com canal de reporte ([modelo](../SECURITY.md)).
- [ ] `.gitignore` cobrindo `.env`, chaves e builds. `.env.example` sem valores reais.
- [ ] Branch protection/ruleset na `main`: PR, revisão e status checks obrigatórios.
- [ ] Secret scanning + push protection + Dependabot alerts ativados.
- [ ] Pre-commit com gitleaks ([config](../configs/pre-commit/)).
- [ ] Workflow de segurança no CI ([security.yml](../configs/ci/security.yml)) e [dependabot.yml](../configs/ci/dependabot.yml).
- [ ] `CODEOWNERS` para pastas sensíveis (auth, infra, CI).

## Design
- [ ] Threat model inicial ([template](../templates/threat-model.md)).
- [ ] Dados classificados e base legal definida ([data-privacy](../guidelines/data-privacy.md)).
- [ ] Nível ASVS alvo definido (L1, L2 ou L3).

## Aplicação
- [ ] Autenticação por provedor/biblioteca consolidada, com MFA disponível.
- [ ] Modelo de autorização centralizado, negando por padrão.
- [ ] Validação de entrada com schema em todas as bordas.
- [ ] ORM/queries parametrizadas.
- [ ] Headers de segurança e CSP ([configs](../configs/http-headers/)).
- [ ] Rate limit em autenticação e endpoints caros.
- [ ] Logs estruturados com redação de campos sensíveis.
- [ ] Erros genéricos para o usuário.

## Infra
- [ ] Segredos em gerenciador. CI → nuvem via OIDC.
- [ ] Container não-root, imagem mínima e fixada ([docker](../configs/docker/)).
- [ ] TLS em todo lugar, inclusive no banco.
- [ ] Backups criptografados e com restauração testada.
- [ ] Ambientes separados (dev, staging, prod) com contas/projetos distintos.
- [ ] Monitoramento e alertas de eventos de segurança.
