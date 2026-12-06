# Agent Skills

Skills no formato `SKILL.md` (frontmatter `name` + `description` e instruções em Markdown), compatíveis com Claude Code e outros agentes que seguem o padrão [Agent Skills](https://agentskills.io/).

| Skill | O que faz |
|---|---|
| [security-review](security-review/SKILL.md) | Revisão de segurança de código/PR com achados priorizados |
| [threat-modeling](threat-modeling/SKILL.md) | Threat model STRIDE preenchido a partir de uma feature |
| [secure-scaffold](secure-scaffold/SKILL.md) | Aplica este baseline a um projeto |

## Instalação

```bash
# Claude Code: skills do projeto
mkdir -p .claude/skills
cp -r skills/* .claude/skills/

# Ou para todos os seus projetos
cp -r skills/* ~/.claude/skills/
```

As skills referenciam arquivos deste repositório (`guidelines/`, `templates/`...). Se instalar em outro projeto, mantenha este repo acessível (submódulo, clone local) ou ajuste os caminhos.
