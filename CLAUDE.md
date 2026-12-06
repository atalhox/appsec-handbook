# CLAUDE.md

@AGENTS.md

As regras de [`AGENTS.md`](AGENTS.md), importadas acima, valem para este repositório e para qualquer projeto que o referencie.

> Num projeto seu, use a mesma linha `@caminho/para/AGENTS.md` no `CLAUDE.md`: o Claude Code importa o arquivo. Um link Markdown comum não é carregado automaticamente.

## Neste repositório

- Conteúdo em português (pt-BR), com termos técnicos em inglês quando forem o padrão da área.
- Um tema por arquivo. Seja prescritivo: o que fazer, o que nunca fazer e um exemplo de código.
- Sempre cite a fonte oficial e a versão (OWASP, NIST, CWE, documentação do fornecedor).
- Nunca inclua segredos reais, nomes de sistemas internos ou vulnerabilidades não corrigidas.
- Skills ficam em `skills/<nome>/SKILL.md`, com frontmatter `name` e `description`. Depois de mudar um guia citado por uma skill, rode `python3 tools/sync_skill_references.py`.
- Ao alterar um arquivo, atualize a linha `> Última revisão:` dele e registre a mudança no `CHANGELOG.md`.
- Valide localmente antes do PR: `markdownlint-cli2 "**/*.md"` e os checks de `.github/workflows/validate.yml`.
