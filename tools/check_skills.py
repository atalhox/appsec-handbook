"""Confere o frontmatter das Agent Skills em skills/*/SKILL.md.

Regras (formato Agent Skills, https://agentskills.io/):
- começa com um bloco YAML entre linhas '---';
- tem `name` e `description` não vazios;
- `name` é igual ao nome da pasta, em kebab-case, com até 64 caracteres;
- `description` tem até 1024 caracteres;
- todo arquivo citado como `references/...` existe na pasta da skill.
"""
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent / "skills"
errors: list[str] = []

for skill_md in sorted(root.glob("*/SKILL.md")):
    folder = skill_md.parent.name
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        errors.append(f"{skill_md}: sem frontmatter YAML")
        continue
    pairs = (line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    fields = {k.strip(): v.strip() for k, v in pairs}
    name, desc = fields.get("name", ""), fields.get("description", "")
    if name != folder:
        errors.append(f"{skill_md}: name '{name}' difere da pasta '{folder}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"{skill_md}: name inválido (kebab-case, até 64 caracteres)")
    if not desc or len(desc) > 1024:
        errors.append(f"{skill_md}: description vazia ou com mais de 1024 caracteres")
    for ref in set(re.findall(r"references/[\w./-]+\.md", text)):
        if not (skill_md.parent / ref).is_file():
            errors.append(f"{skill_md}: cita {ref}, que não existe")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(list(root.glob('*/SKILL.md')))} skills válidas")
