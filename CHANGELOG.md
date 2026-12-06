# Changelog

Todas as mudanças relevantes deste handbook. Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/); versões por data (`vAAAA.MM.N`).

Se você copiou arquivos para um projeto, procure aqui por **Corrigido** e **Mudou**: são as mudanças que podem exigir ação do seu lado.

## Não lançado

### Corrigido

- `configs/http-headers/next.config.mjs`: a CSP estática com `script-src 'self'` quebrava o App Router em produção (o Next.js injeta scripts inline para hidratar a página). A CSP saiu do `next.config.mjs` e foi para o novo `next-proxy.mjs`, com nonce por requisição. **Ação:** se você copiou a versão anterior e o site funcionava, confira se alguém não acrescentou `'unsafe-inline'`; para uma CSP efetiva, adote o `proxy.js`.
- `configs/http-headers/express-helmet.ts`: o middleware de CSRF devolvia 403 a webhooks (sem `Origin` nem `Authorization`), e o `express.json` global consumia o corpo que a rota precisa para verificar a assinatura. Nova opção `applySecurity(app, { webhookPaths: ["/webhooks/"] })`, que exige barra no fim do prefixo. **Ação:** se você recebe webhooks, passe a opção.
- `configs/ci/dependabot.yml` e `.github/dependabot.yml`: *cooldown* de 3 para 7 dias. A regra `dependabot-missing-cooldown` do Semgrep `p/default` exige 7, então o `security.yml` do próprio handbook reprovava quem copiasse os dois juntos. **Ação:** se você copiou o `dependabot.yml`, troque `default-days: 3` por `7`.
- Skill `security-review`: o `SKILL.md` pedia revisão de Dockerfile, IaC e CI/CD, mas não trazia `cloud-iac.md`. Agora `references/` inclui também `logging-monitoring.md`, `data-privacy.md` e `security-testing.md`.

- O check `Skills` do `validate` falhava na `main` depois dos PRs do Dependabot (#2 e #3), porque `skills/secure-scaffold/assets/` guardava cópias dos Dockerfiles que o Dependabot não atualiza. `assets/` deixou de ser versionado: é gerado por `tools/sync_skill_references.py` e empacotado em cada release (`release.yml`). O check passa a conferir só `references/`.
- `lychee.toml`: o site do handbook voltou a ser checado, agora que o GitHub Pages está ligado.
- `configs/docker/Dockerfile.node`: o comentário do distroless não fixa mais a versão 22.

### Adicionado

- Skill `repo-audit`: audita um repositório inteiro (inventário da superfície de ataque, scanners, revisão manual por área) e corrige cada vulnerabilidade confirmada com teste de regressão, commit separado, nova varredura e relatório. Não age sozinha em segredos vazados, migrações, mudanças de autenticação ou produção.
- `guidelines/input-validation.md`: exemplo completo de busca de URL sem SSRF em Node (`examples/ssrf-safe-fetch.ts`, checado pelo `tsc` no CI), incluindo IP literal, que não passa pelo `lookup`; seção sobre Zip Slip e zip bomb com exemplos em Python.
- `guidelines/api-security.md`: seção sobre condições de corrida (TOCTOU, CWE-362) em saldo, cupom e estoque.

- Checks do CI obrigatórios na `main`: `terraform.tfvars.example` traz a lista dos checks deste repositório, e os checks passam a ser exigidos do app GitHub Actions (`status_checks_integration_id`).

### Mudou

- O job do site agora se chama `Site (mkdocs build)` (antes, `build`).
- Imagens base dos exemplos atualizadas pelo Dependabot: `node:26-bookworm-slim` (Node.js 26, LTS desde outubro de 2026) e `python:3.15-slim` (Python 3.15.0, lançado em outubro de 2026).
- Instalação das skills: pelo `.zip` de cada release ou gerando `assets/` antes de copiar de um clone.

## v2026.12.0 - 2026-12-06

### Corrigido

- `configs/http-headers/express-helmet.ts`: o handler de erro era registrado antes das rotas e não capturava erros delas. Agora o arquivo exporta `applySecurity(app)` e `errorHandler`, que deve ser registrado depois das rotas. **Ação:** se você copiou a versão anterior, mova o handler de erro para depois das suas rotas.
- `configs/http-headers/express-helmet.ts`: adicionada proteção CSRF por `Origin`/`Sec-Fetch-Site` (o exemplo usava `credentials: true` sem CSRF).
- `configs/http-headers/fastapi.py`: a documentação interativa ligava quando `ENV` não estava definida (falha aberta); agora só liga com `ENV=development`. A remoção do header `server` no middleware não funcionava; use `uvicorn --no-server-header`.
- `configs/kubernetes/`: o `Namespace` vinha depois do `Deployment` e nenhum objeto declarava `namespace`, então o Pod Security `restricted` podia não se aplicar. Agora o namespace vem primeiro, todos os objetos o declaram e a `ServiceAccount` está no arquivo.
- `configs/docker/Dockerfile.python`: `uv:latest` trocado por versão fixa; `--no-server-header` e `--forwarded-allow-ips` no Uvicorn.
- `configs/docker/Dockerfile.node`: `USER` numérico (necessário para `runAsNonRoot` no Kubernetes) e `HEALTHCHECK` em forma JSON.
- `configs/ci/security.yml`: imagem do Semgrep com versão fixa; gitleaks instalado do release com verificação de SHA-256 (antes, imagem por tag).

### Adicionado

- Guias: `error-handling.md`, `api-security.md` (inclui webhooks e GraphQL), `ai-agents.md` (agentes, ferramentas, MCP), `cloud-iac.md`, `security-testing.md` (DAST com ZAP, fuzzing, testes de autorização) e `vulnerability-management.md` (KEV, EPSS, prazos, exceções, VEX).
- Standard `owasp-agentic-top10.md` (OWASP Top 10 for Agentic Applications 2026).
- `asvs-checklist.md` com os IDs oficiais dos requisitos do ASVS 5.0.0 e o nível de cada item.
- Exemplos em Go e Java em validação de entrada, autenticação, criptografia e tratamento de erros.
- `cwe.md`: CWE-601, 611, 1336, 915, 639, 384, 307, 345/347, 209, 636/755, 1333, 1321, 284/732 e 1427.
- `AGENTS.md`: seção sobre como o agente deve operar (conteúdo do repositório não é instrução, não ler segredos, confirmar ações irreversíveis, não enfraquecer controles).
- Skills `secret-leak-response` e `dependency-review`. Todas as skills agora são autocontidas (`references/` e `assets/` gerados por `tools/sync_skill_references.py`).
- `templates/security-policy.md`: modelo de `SECURITY.md` com prazos, porto seguro, divulgação coordenada e `security.txt`.
- Terraform: status checks obrigatórios (opcional), `GITHUB_TOKEN` só leitura por padrão, imports que faltavam e exemplos de backend remoto.
- Repositório: workflow `validate` (markdownlint, lychee, actionlint, zizmor, terraform, hadolint, kubeconform, ruff, tsc, skills), `CODEOWNERS`, modelos de PR e issue, pre-commit, Dependabot para Docker, Terraform, pre-commit e npm, `LICENSE-docs` (CC BY 4.0), `CONTRIBUTING.md`, site MkDocs e lembrete trimestral de revisão.
- Linha `> Última revisão:` em todos os arquivos de conteúdo.

### Mudou

- `CLAUDE.md` passa a importar o `AGENTS.md` com `@AGENTS.md` (um link Markdown não é carregado pelo Claude Code).
- Hooks do pre-commit fixados por SHA (`pre-commit autoupdate --freeze`).
- Nota sobre a herança de `add_header` no nginx.

## Antes de v2026.12.0

- Estrutura inicial: standards, guidelines, configs, checklists, templates, skills e baseline do GitHub em Terraform.
