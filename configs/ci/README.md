# CI/CD (GitHub Actions)

> Última revisão: 2026-12

| Arquivo | Destino no seu projeto | O que faz |
|---|---|---|
| [security.yml](security.yml) | `.github/workflows/security.yml` | gitleaks, Semgrep, CodeQL, dependency review e Trivy |
| [dependabot.yml](dependabot.yml) | `.github/dependabot.yml` | Atualizações de dependências e de actions |

## Ative também no GitHub (Settings)

> Prefere configurar como código? Use o exemplo em Terraform: [`configs/github/terraform/`](../github/terraform/).

- **Code security:** Dependabot alerts, Secret scanning e **Push protection**.
- **Branch protection / Rulesets** na `main`: PR obrigatório, revisão de pelo menos 1 pessoa, status checks obrigatórios (os jobs acima), sem force push.
- **Actions:** permissões padrão do `GITHUB_TOKEN` como *read-only*; exigir aprovação para workflows de forks.
- **Private vulnerability reporting** ligado.

## Boas práticas de workflow

- `permissions:` mínimas por job.
- Actions de terceiros fixadas por SHA (o Dependabot atualiza).
- `persist-credentials: false` no checkout quando o job não faz push.
- Nunca interpole `${{ github.event.* }}` direto em `run:`. Ver [dependencies.md](../../guidelines/dependencies.md).
- Para deploy na nuvem, use OIDC (`id-token: write`) em vez de chaves fixas.
- Para auditar seus workflows: [zizmor](https://github.com/zizmorcore/zizmor).
