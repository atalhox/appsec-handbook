# Configs

> Última revisão: 2026-12

Configurações prontas para copiar. Revise e ajuste para o seu caso: **nenhuma configuração é segura em todos os contextos.**

| Pasta | Conteúdo |
|---|---|
| [http-headers/](http-headers/) | CSP, HSTS e demais headers para nginx, Next.js, Express (helmet) e FastAPI |
| [docker/](docker/) | Dockerfiles endurecidos (Node e Python) e `.dockerignore` |
| [kubernetes/](kubernetes/) | Namespace com Pod Security `restricted`, Deployment endurecido, ServiceAccount sem token e NetworkPolicy deny-by-default |
| [ci/](ci/) | GitHub Actions (CodeQL, Semgrep, gitleaks, Trivy, dependency review) e Dependabot |
| [pre-commit/](pre-commit/) | Hooks para bloquear segredos antes do commit |
| [github/terraform/](github/terraform/) | Proteções do GitHub (secret scanning, Dependabot, regra da `main`, `GITHUB_TOKEN` só leitura) como código |

## Sobre versões fixadas

Tudo é fixado em uma versão exata, verificável:

| O quê | Como | Quem atualiza |
|---|---|---|
| Actions do GitHub | SHA de commit, versão em comentário | Dependabot (`github-actions`) |
| Binários baixados no CI (gitleaks, actionlint, kubeconform) | Versão + SHA-256 do release, conferido com `sha256sum --check` | Manual, na revisão trimestral |
| Imagens Docker | Versão exata (em produção, acrescente o digest `@sha256:`) | Dependabot (`docker`) |
| Hooks do pre-commit | SHA de commit (`autoupdate --freeze`) | Dependabot (`pre-commit`) |
| Provider do Terraform | `~>` + `.terraform.lock.hcl` no seu projeto | Dependabot (`terraform`) |

Os valores foram conferidos em dezembro de 2026. **Todos os arquivos desta pasta são validados no CI** ([`validate.yml`](../.github/workflows/validate.yml)): se um exemplo quebrar, o PR não passa.
