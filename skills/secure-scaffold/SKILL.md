---
name: secure-scaffold
description: Aplica o baseline de segurança a um projeto novo ou existente, adicionando AGENTS.md, SECURITY.md, .gitignore, pre-commit, workflows de CI, Dependabot, headers e Dockerfile endurecido. Use ao criar um repositório ou quando pedirem para "deixar o projeto seguro por padrão".
---

# Secure scaffold

Aplique o baseline deste handbook ao projeto atual. **Não sobrescreva** arquivos existentes sem mostrar o diff e confirmar.

## 1. Detecte o contexto
- Linguagens e frameworks (`package.json`, `pyproject.toml`, `go.mod`...).
- Existência de Dockerfile, Kubernetes, `.github/workflows/`, `.pre-commit-config.yaml`.
- Plataforma de deploy (Vercel, AWS, GCP, Fly...).

## 2. Arquivos a adicionar ou ajustar

| Arquivo | Fonte no handbook | Observação |
|---|---|---|
| `AGENTS.md` | `AGENTS.md` | Se já existir, adicione uma seção "Segurança" com link para o handbook |
| `SECURITY.md` | `SECURITY.md` | Ajuste o canal de contato |
| `.gitignore` | (mesclar) | Garanta `.env`, `.env.*`, `!.env.example`, `*.pem`, `*.key` |
| `.env.example` | — | Liste as variáveis usadas, com valores fictícios |
| `.pre-commit-config.yaml` | `configs/pre-commit/` | |
| `.github/workflows/security.yml` | `configs/ci/security.yml` | Ajuste a matriz do CodeQL às linguagens detectadas; remova jobs que não se aplicam |
| `.github/dependabot.yml` | `configs/ci/dependabot.yml` | Mantenha só os ecossistemas presentes |
| Headers | `configs/http-headers/` | Escolha o arquivo do framework detectado |
| `Dockerfile` / `.dockerignore` | `configs/docker/` | Só se o projeto usar containers |

## 3. Verificações no código existente (relatar, não corrigir sem pedir)
- Segredos commitados: rode `gitleaks git --redact` se disponível.
- Variáveis públicas sensíveis (`NEXT_PUBLIC_*`, `VITE_*`).
- `verify=False`, `rejectUnauthorized: false`, CORS `*`, `eval`, SQL concatenado.

## 4. Finalize
- Liste os arquivos criados ou alterados.
- Liste o que precisa ser feito manualmente no GitHub (secret scanning, push protection, branch protection; ver `configs/ci/README.md`).
- Recomende o próximo passo: `checklists/new-project.md`.
