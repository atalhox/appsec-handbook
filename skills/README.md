# Agent Skills

Skills no formato `SKILL.md` (frontmatter `name` + `description` e instruções em Markdown), compatíveis com Claude Code e outros agentes que seguem o padrão [Agent Skills](https://agentskills.io/).

| Skill | O que faz |
|---|---|
| [security-review](security-review/SKILL.md) | Revisão de segurança de código/PR com achados priorizados |
| [threat-modeling](threat-modeling/SKILL.md) | Threat model STRIDE (com LLM e Agentic Top 10) preenchido a partir de uma feature |
| [secure-scaffold](secure-scaffold/SKILL.md) | Aplica este baseline a um projeto |
| [secret-leak-response](secret-leak-response/SKILL.md) | Resposta a segredo vazado: revogar, investigar uso, limpar e prevenir |
| [dependency-review](dependency-review/SKILL.md) | Avalia pacote novo, PR do Dependabot ou alerta de CVE |

## Instalação

Cada skill é **autocontida**: os guias e modelos que ela usa estão dentro da própria pasta, em `references/` e `assets/`. Basta copiar a pasta.

```bash
# Claude Code: skills do projeto
mkdir -p .claude/skills
cp -r skills/* .claude/skills/

# Ou para todos os seus projetos
cp -r skills/* ~/.claude/skills/
```

## Para quem mantém este repositório

Os arquivos em `references/` e `assets/` são **cópias geradas** dos originais do handbook (o mapeamento fica em [`tools/sync_skill_references.py`](../tools/sync_skill_references.py)). Não edite as cópias: altere o original e rode

```bash
python3 tools/sync_skill_references.py
```

O CI (`validate.yml`) falha se alguma cópia estiver desatualizada e confere o frontmatter de cada skill ([`tools/check_skills.py`](../tools/check_skills.py)).
