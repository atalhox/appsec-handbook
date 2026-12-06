---
name: secure-scaffold
description: Aplica o baseline de segurança a um projeto novo ou existente, adicionando AGENTS.md, SECURITY.md, .gitignore, pre-commit, workflows de CI, Dependabot, headers e Dockerfile endurecido. Use ao criar um repositório ou quando pedirem para "deixar o projeto seguro por padrão".
---

# Secure scaffold

Os arquivos-modelo estão em `assets/` e o checklist em `references/` (dentro desta skill). Se `assets/` não existir, a skill foi copiada de um clone sem gerar os arquivos: peça para rodar `python3 tools/sync_skill_references.py` no handbook, ou instale o pacote do release. Remova a linha de comentário `<!-- Cópia gerada ... -->` dos arquivos Markdown ao copiá-los.

Aplique o baseline deste handbook ao projeto atual. **Não sobrescreva** arquivos existentes sem mostrar o diff e confirmar.

## 1. Detecte o contexto

- Linguagens e frameworks (`package.json`, `pyproject.toml`, `go.mod`...).
- Existência de Dockerfile, Kubernetes, `.github/workflows/`, `.pre-commit-config.yaml`.
- Plataforma de deploy (Vercel, AWS, GCP, Fly...).

## 2. Arquivos a adicionar ou ajustar

| Arquivo | Fonte no handbook | Observação |
|---|---|---|
| `AGENTS.md` | `assets/AGENTS.md` | Se já existir, adicione uma seção "Segurança" com link para o handbook. Se houver `CLAUDE.md`, inclua a linha `@AGENTS.md` |
| `SECURITY.md` | `assets/security-policy.md` | Remova a nota do topo e preencha o que está entre `<>` |
| `.gitignore` | (mesclar) | Garanta `.env`, `.env.*`, `!.env.example`, `*.pem`, `*.key` |
| `.env.example` | — | Liste as variáveis usadas, com valores fictícios |
| `.pre-commit-config.yaml` | `assets/pre-commit-config.yaml` | |
| `.github/workflows/security.yml` | `assets/security.yml` | Ajuste a matriz do CodeQL às linguagens detectadas; remova jobs que não se aplicam |
| `.github/dependabot.yml` | `assets/dependabot.yml` | Mantenha só os ecossistemas presentes |
| Headers | `assets/http-headers/` | Escolha o arquivo do framework detectado. Next.js: `next.config.mjs` e `next-proxy.mjs` (salve como `proxy.js`, CSP com nonce). Express com webhooks: passe `webhookPaths` |
| `Dockerfile` / `.dockerignore` | `assets/Dockerfile.*`, `assets/dockerignore` (renomeie para `.dockerignore`) | Só se o projeto usar containers |

## 3. Verificações no código existente (relatar, não corrigir sem pedir)

- Segredos commitados: rode `gitleaks git --redact` se disponível.
- Variáveis públicas sensíveis (`NEXT_PUBLIC_*`, `VITE_*`).
- `verify=False`, `rejectUnauthorized: false`, CORS `*`, `eval`, SQL concatenado.

## 4. Finalize

- Liste os arquivos criados ou alterados.
- Liste o que precisa ser feito manualmente no GitHub (secret scanning, push protection, branch protection, `GITHUB_TOKEN` só leitura, private vulnerability reporting). Para vários repositórios, sugira o Terraform em <https://github.com/atalhox/appsec-handbook/tree/main/configs/github/terraform>.
- Recomende o próximo passo: `references/new-project.md`.
