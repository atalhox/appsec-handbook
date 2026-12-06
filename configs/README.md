# Configs

Configurações prontas para copiar. Revise e ajuste para o seu caso: **nenhuma configuração é segura em todos os contextos.**

| Pasta | Conteúdo |
|---|---|
| [http-headers/](http-headers/) | CSP, HSTS e demais headers para nginx, Next.js, Express (helmet) e FastAPI |
| [docker/](docker/) | Dockerfiles endurecidos (Node e Python) e `.dockerignore` |
| [kubernetes/](kubernetes/) | Deployment com `securityContext` restritivo e NetworkPolicy deny-by-default |
| [ci/](ci/) | GitHub Actions (CodeQL, Semgrep, gitleaks, Trivy, dependency review) e Dependabot |
| [pre-commit/](pre-commit/) | Hooks para bloquear segredos antes do commit |
| [github/terraform/](github/terraform/) | Proteções do GitHub (secret scanning, Dependabot, regra da `main`) como código |

## Sobre versões fixadas

Os workflows fixam actions por **SHA de commit**, com a versão em comentário. Os SHAs foram conferidos em dezembro de 2026. O Dependabot (`package-ecosystem: github-actions`) os mantém atualizados.
