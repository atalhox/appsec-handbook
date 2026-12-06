# AppSec Handbook

> Baseline de segurança para construir aplicações seguras por padrão, escrito para pessoas **e** para agentes de IA.

Este repositório reúne, em um só lugar:

- **Padrões de referência** (OWASP Top 10, API Top 10, LLM Top 10, Agentic Top 10, ASVS com IDs oficiais, MASVS, CWE) traduzidos em ações práticas.
- **Guias** do que fazemos e do que não fazemos (autenticação, autorização, segredos, criptografia, logs, erros, APIs e webhooks, agentes de IA e MCP, nuvem e IaC, dependências, testes, gestão de vulnerabilidades, privacidade/LGPD), com exemplos em TypeScript, Python, Go e Java.
- **Configurações prontas** para copiar (headers HTTP, Docker, Kubernetes, CI/CD, pre-commit).
- **Checklists** para novos projetos, revisão de PR e release.
- **Templates** de threat model, spec de segurança, resposta a incidentes e política de segurança (`SECURITY.md`).
- **Contexto para IA**: `AGENTS.md`, `CLAUDE.md` e Agent Skills (`skills/*/SKILL.md`).

## Como usar

| Você quer... | Vá para |
|---|---|
| Começar um projeto novo | [`checklists/new-project.md`](checklists/new-project.md) |
| Revisar um PR | [`checklists/pr-review.md`](checklists/pr-review.md) |
| Auditar e corrigir um repositório inteiro com um agente | [`skills/repo-audit`](skills/repo-audit/SKILL.md) |
| Preparar um release | [`checklists/pre-release.md`](checklists/pre-release.md) |
| Entender uma categoria de risco | [`standards/`](standards/) |
| Saber "como fazemos X" | [`guidelines/`](guidelines/) |
| Copiar uma configuração segura | [`configs/`](configs/) |
| Modelar ameaças de uma feature | [`templates/threat-model.md`](templates/threat-model.md) |
| Responder a um incidente | [`templates/incident-response.md`](templates/incident-response.md) |
| Construir um app com agentes ou MCP | [`guidelines/ai-agents.md`](guidelines/ai-agents.md) |
| Definir prazos de correção de vulnerabilidades | [`guidelines/vulnerability-management.md`](guidelines/vulnerability-management.md) |
| Aplicar as proteções do GitHub em vários repositórios | [`configs/github/terraform/`](configs/github/terraform/) |

### Usando com agentes de IA

- **Num projeto seu:** copie [`AGENTS.md`](AGENTS.md) para a raiz do projeto. Agentes como Codex, Cursor e outros leem `AGENTS.md` automaticamente. No Claude Code, coloque a linha `@AGENTS.md` no `CLAUDE.md` para importar o arquivo (um link Markdown comum não é carregado).
- **Skills:** copie as pastas de [`skills/`](skills/) para o diretório de skills do seu agente (por exemplo, `.claude/skills/` no Claude Code). Cada skill é autocontida: leva junto os guias e modelos de que precisa. Instale pelo pacote `.zip` de cada [release](https://github.com/atalhox/appsec-handbook/releases) ou veja [`skills/README.md`](skills/README.md).
- **Como base de conhecimento (RAG):** os arquivos são Markdown simples, com um tema por arquivo, prontos para indexar.
- **Como site:** o conteúdo também está publicado, com busca, em <https://atalhox.github.io/appsec-handbook/> (ver [`mkdocs.yml`](mkdocs.yml)).
- **Fixando uma versão:** use um release (tag `vAAAA.MM.N`) como submódulo ou referência, e acompanhe as mudanças no [`CHANGELOG.md`](CHANGELOG.md).

## Estrutura

```text
.
├── AGENTS.md              # Regras de segurança para agentes de IA
├── CLAUDE.md              # Aponta para AGENTS.md
├── SECURITY.md            # Como reportar vulnerabilidades neste repo
├── CHANGELOG.md           # O que mudou em cada versão
├── standards/             # Padrões externos → ações práticas
├── guidelines/            # Como fazemos aqui, por tema
├── configs/               # Configurações prontas para copiar
├── checklists/            # Listas de verificação
├── templates/             # Threat model, spec, incidente
├── skills/                # Agent Skills autocontidas (SKILL.md + references/)
└── tools/                 # Scripts de manutenção e validação do próprio repo
```

## Princípios

1. **Seguro por padrão.** A opção mais fácil deve ser a segura.
2. **Defesa em profundidade.** Nenhum controle sozinho é suficiente.
3. **Menor privilégio.** Pessoas, serviços e tokens só com o acesso necessário.
4. **Nunca confie na entrada.** Tudo que vem de fora (usuário, API, arquivo, LLM) é hostil até prova em contrário.
5. **Falhe fechado.** Em caso de erro, negue o acesso.
6. **Automatize.** Controles que dependem de memória humana falham. Coloque no CI.

## Contribuindo

Veja [`CONTRIBUTING.md`](CONTRIBUTING.md). Em resumo: um tema por arquivo, prescritivo, com fonte oficial e versão, exemplos testados pelo CI, e **nunca** segredos reais, nomes de sistemas internos ou vulnerabilidades não corrigidas.

## Referências principais

- [OWASP Top 10:2025](https://owasp.org/Top10/)
- [OWASP ASVS 5.0](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/)
- [OWASP Top 10 for LLM Applications (2025)](https://genai.owasp.org/llm-top-10/)
- [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/top-10-for-agentic-applications-2026/)
- [OWASP MASVS](https://mas.owasp.org/MASVS/)
- [CWE Top 25](https://cwe.mitre.org/top25/)
- [NIST SSDF (SP 800-218)](https://csrc.nist.gov/projects/ssdf)

## Licença

Código e configurações: [MIT](LICENSE). Documentação: [CC BY 4.0](LICENSE-docs).
