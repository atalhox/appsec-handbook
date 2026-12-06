# AppSec Handbook

> Baseline de segurança para construir aplicações seguras por padrão, escrito para pessoas **e** para agentes de IA.

Este repositório reúne, em um só lugar:

- **Padrões de referência** (OWASP Top 10, API Top 10, LLM Top 10, ASVS, MASVS, CWE) traduzidos em ações práticas.
- **Guias** do que fazemos e do que não fazemos (autenticação, autorização, segredos, criptografia, logs, dependências, privacidade/LGPD).
- **Configurações prontas** para copiar (headers HTTP, Docker, Kubernetes, CI/CD, pre-commit).
- **Checklists** para novos projetos, revisão de PR e release.
- **Templates** de threat model, spec de segurança e resposta a incidentes.
- **Contexto para IA**: `AGENTS.md`, `CLAUDE.md` e Agent Skills (`skills/*/SKILL.md`).

## Como usar

| Você quer... | Vá para |
|---|---|
| Começar um projeto novo | [`checklists/new-project.md`](checklists/new-project.md) |
| Revisar um PR | [`checklists/pr-review.md`](checklists/pr-review.md) |
| Preparar um release | [`checklists/pre-release.md`](checklists/pre-release.md) |
| Entender uma categoria de risco | [`standards/`](standards/) |
| Saber "como fazemos X" | [`guidelines/`](guidelines/) |
| Copiar uma configuração segura | [`configs/`](configs/) |
| Modelar ameaças de uma feature | [`templates/threat-model.md`](templates/threat-model.md) |
| Responder a um incidente | [`templates/incident-response.md`](templates/incident-response.md) |

### Usando com agentes de IA

- **Num projeto seu:** copie [`AGENTS.md`](AGENTS.md) para a raiz do projeto (ou referencie-o a partir do `AGENTS.md`/`CLAUDE.md` existente). Agentes de código como Claude Code, Codex, Cursor e outros leem esse arquivo automaticamente.
- **Skills:** copie as pastas de [`skills/`](skills/) para o diretório de skills do seu agente (por exemplo, `.claude/skills/` no Claude Code). Cada skill tem um `SKILL.md` com frontmatter `name`/`description`.
- **Como base de conhecimento (RAG):** os arquivos são Markdown simples, com um tema por arquivo, prontos para indexar.

## Estrutura

```
.
├── AGENTS.md              # Regras de segurança para agentes de IA
├── CLAUDE.md              # Aponta para AGENTS.md
├── SECURITY.md            # Como reportar vulnerabilidades neste repo
├── standards/             # Padrões externos → ações práticas
├── guidelines/            # Como fazemos aqui, por tema
├── configs/               # Configurações prontas para copiar
├── checklists/            # Listas de verificação
├── templates/             # Threat model, spec, incidente
└── skills/                # Agent Skills (SKILL.md)
```

## Princípios

1. **Seguro por padrão.** A opção mais fácil deve ser a segura.
2. **Defesa em profundidade.** Nenhum controle sozinho é suficiente.
3. **Menor privilégio.** Pessoas, serviços e tokens só com o acesso necessário.
4. **Nunca confie na entrada.** Tudo que vem de fora (usuário, API, arquivo, LLM) é hostil até prova em contrário.
5. **Falhe fechado.** Em caso de erro, negue o acesso.
6. **Automatize.** Controles que dependem de memória humana falham. Coloque no CI.

## Contribuindo

1. Abra uma issue ou PR.
2. Um tema por arquivo. Seja prescritivo: o que fazer e o que nunca fazer, com exemplos de código.
3. Cite a fonte oficial (OWASP, NIST, CWE, documentação do fornecedor) e a versão.
4. **Nunca** inclua segredos reais, nomes de sistemas internos ou vulnerabilidades ainda não corrigidas.

## Referências principais

- [OWASP Top 10:2025](https://owasp.org/Top10/)
- [OWASP ASVS 5.0](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/)
- [OWASP Top 10 for LLM Applications (2025)](https://genai.owasp.org/)
- [OWASP MASVS](https://mas.owasp.org/MASVS/)
- [CWE Top 25](https://cwe.mitre.org/top25/)
- [NIST SSDF (SP 800-218)](https://csrc.nist.gov/projects/ssdf)

## Licença

Código e configurações: [MIT](LICENSE). Documentação: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
