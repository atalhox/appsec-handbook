# Agent Skills

Skills no formato `SKILL.md` (frontmatter `name` + `description` e instruções em Markdown), compatíveis com Claude Code e outros agentes que seguem o padrão [Agent Skills](https://agentskills.io/).

| Skill | O que faz |
|---|---|
| [repo-audit](repo-audit/SKILL.md) | Auditoria de um repositório inteiro e correção das vulnerabilidades, com teste de regressão e relatório |
| [security-review](security-review/SKILL.md) | Revisão de segurança de código/PR com achados priorizados |
| [threat-modeling](threat-modeling/SKILL.md) | Threat model STRIDE (com LLM e Agentic Top 10) preenchido a partir de uma feature |
| [secure-scaffold](secure-scaffold/SKILL.md) | Aplica este baseline a um projeto |
| [secret-leak-response](secret-leak-response/SKILL.md) | Resposta a segredo vazado: revogar, investigar uso, limpar e prevenir |
| [dependency-review](dependency-review/SKILL.md) | Avalia pacote novo, PR do Dependabot ou alerta de CVE |

## Instalação

Cada skill é **autocontida**: os guias e modelos que ela usa ficam dentro da própria pasta, em `references/` e `assets/`.

**Opção 1: pacote do release (recomendado).** Cada [release](https://github.com/atalhox/appsec-handbook/releases) traz um `.zip` por skill, já com `references/` e `assets/`, e um `SHA256SUMS.txt` para conferir.

```bash
sha256sum --check --ignore-missing SHA256SUMS.txt
unzip security-review.zip -d ~/.claude/skills/   # ou .claude/skills/ no projeto
```

**Opção 2: a partir de um clone.** `assets/` não fica no Git (é gerado de `configs/`), então gere antes de copiar:

```bash
python3 tools/sync_skill_references.py
mkdir -p .claude/skills && cp -r skills/* .claude/skills/   # ou ~/.claude/skills/
```

## Para quem mantém este repositório

Os arquivos em `references/` e `assets/` são **cópias geradas** dos originais do handbook (o mapeamento fica em [`tools/sync_skill_references.py`](../tools/sync_skill_references.py)). Não edite as cópias: altere o original e rode

```bash
python3 tools/sync_skill_references.py
```

- `references/` (guias em Markdown) é versionado. O CI (`validate.yml`) falha se estiver desatualizado e confere o frontmatter de cada skill ([`tools/check_skills.py`](../tools/check_skills.py)).
- `assets/` (configurações) **não** é versionado: os originais em `configs/` são atualizados pelo Dependabot, e uma cópia no Git quebraria o CI a cada PR dele. O workflow [`release.yml`](../.github/workflows/release.yml) gera e empacota tudo a cada release.
