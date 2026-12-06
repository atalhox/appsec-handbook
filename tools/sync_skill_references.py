"""Copia para dentro de cada skill os arquivos do handbook que ela usa.

- `references/` (guias em Markdown) é versionado no Git e conferido no CI.
- `assets/` (arquivos de configuração) NÃO é versionado: é gerado na hora, porque
  o Dependabot atualiza os originais em configs/ e uma cópia versionada ficaria
  sempre para trás. Os releases trazem cada skill empacotada com os assets.

Links relativos das cópias viram URLs absolutas do GitHub.

Uso:
  python3 tools/sync_skill_references.py          # gera references/ e assets/
  python3 tools/sync_skill_references.py --check  # confere references/ (CI); sai com 1 se houver diferença
"""
from __future__ import annotations

import pathlib
import posixpath
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/atalhox/appsec-handbook/blob/main"

# skill -> {destino dentro da skill: origem no repositório}
MAPPING: dict[str, dict[str, str]] = {
    "security-review": {
        "references/pr-review.md": "checklists/pr-review.md",
        "references/input-validation.md": "guidelines/input-validation.md",
        "references/authorization.md": "guidelines/authorization.md",
        "references/authentication.md": "guidelines/authentication.md",
        "references/cryptography.md": "guidelines/cryptography.md",
        "references/secrets-management.md": "guidelines/secrets-management.md",
        "references/api-security.md": "guidelines/api-security.md",
        "references/error-handling.md": "guidelines/error-handling.md",
        "references/ai-agents.md": "guidelines/ai-agents.md",
        "references/dependencies.md": "guidelines/dependencies.md",
        "references/cloud-iac.md": "guidelines/cloud-iac.md",
        "references/logging-monitoring.md": "guidelines/logging-monitoring.md",
        "references/data-privacy.md": "guidelines/data-privacy.md",
        "references/security-testing.md": "guidelines/security-testing.md",
    },
    "repo-audit": {
        "references/pr-review.md": "checklists/pr-review.md",
        "references/input-validation.md": "guidelines/input-validation.md",
        "references/authorization.md": "guidelines/authorization.md",
        "references/authentication.md": "guidelines/authentication.md",
        "references/cryptography.md": "guidelines/cryptography.md",
        "references/secrets-management.md": "guidelines/secrets-management.md",
        "references/api-security.md": "guidelines/api-security.md",
        "references/error-handling.md": "guidelines/error-handling.md",
        "references/ai-agents.md": "guidelines/ai-agents.md",
        "references/dependencies.md": "guidelines/dependencies.md",
        "references/vulnerability-management.md": "guidelines/vulnerability-management.md",
        "references/cloud-iac.md": "guidelines/cloud-iac.md",
        "references/logging-monitoring.md": "guidelines/logging-monitoring.md",
        "references/data-privacy.md": "guidelines/data-privacy.md",
        "references/security-testing.md": "guidelines/security-testing.md",
        "references/owasp-top10.md": "standards/owasp-top10.md",
        "references/asvs-checklist.md": "standards/asvs-checklist.md",
        "assets/AGENTS.md": "AGENTS.md",
        "assets/pre-commit-config.yaml": "configs/pre-commit/.pre-commit-config.yaml",
        "assets/security.yml": "configs/ci/security.yml",
        "assets/dependabot.yml": "configs/ci/dependabot.yml",
        "assets/Dockerfile.node": "configs/docker/Dockerfile.node",
        "assets/Dockerfile.python": "configs/docker/Dockerfile.python",
        "assets/dockerignore": "configs/docker/.dockerignore",
        "assets/http-headers/express-helmet.ts": "configs/http-headers/express-helmet.ts",
        "assets/http-headers/fastapi.py": "configs/http-headers/fastapi.py",
        "assets/http-headers/next.config.mjs": "configs/http-headers/next.config.mjs",
        "assets/http-headers/next-proxy.mjs": "configs/http-headers/next-proxy.mjs",
        "assets/http-headers/nginx.conf": "configs/http-headers/nginx.conf",
    },
    "threat-modeling": {
        "references/threat-model.md": "templates/threat-model.md",
        "references/owasp-llm-top10.md": "standards/owasp-llm-top10.md",
        "references/owasp-agentic-top10.md": "standards/owasp-agentic-top10.md",
        "references/data-privacy.md": "guidelines/data-privacy.md",
    },
    "secure-scaffold": {
        "references/new-project.md": "checklists/new-project.md",
        "assets/AGENTS.md": "AGENTS.md",
        "assets/security-policy.md": "templates/security-policy.md",
        "assets/pre-commit-config.yaml": "configs/pre-commit/.pre-commit-config.yaml",
        "assets/security.yml": "configs/ci/security.yml",
        "assets/dependabot.yml": "configs/ci/dependabot.yml",
        "assets/Dockerfile.node": "configs/docker/Dockerfile.node",
        "assets/Dockerfile.python": "configs/docker/Dockerfile.python",
        "assets/dockerignore": "configs/docker/.dockerignore",
        "assets/http-headers/express-helmet.ts": "configs/http-headers/express-helmet.ts",
        "assets/http-headers/fastapi.py": "configs/http-headers/fastapi.py",
        "assets/http-headers/next.config.mjs": "configs/http-headers/next.config.mjs",
        "assets/http-headers/next-proxy.mjs": "configs/http-headers/next-proxy.mjs",
        "assets/http-headers/nginx.conf": "configs/http-headers/nginx.conf",
    },
    "secret-leak-response": {
        "references/secrets-management.md": "guidelines/secrets-management.md",
        "references/incident-response.md": "templates/incident-response.md",
    },
    "dependency-review": {
        "references/dependencies.md": "guidelines/dependencies.md",
        "references/vulnerability-management.md": "guidelines/vulnerability-management.md",
    },
}

LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s]+)\)")


def render(src_rel: str) -> str:
    text = (ROOT / src_rel).read_text(encoding="utf-8")
    if not src_rel.endswith(".md"):
        return text
    src_dir = posixpath.dirname(src_rel)

    def absolutize(m: re.Match[str]) -> str:
        target = posixpath.normpath(posixpath.join(src_dir, m.group(1)))
        return f"]({REPO_URL}/{target})"

    body = LINK.sub(absolutize, text)
    note = f"<!-- Cópia gerada de {src_rel} por tools/sync_skill_references.py. Não edite aqui. -->\n\n"
    return note + body


def main() -> int:
    check = "--check" in sys.argv
    stale: list[str] = []
    for skill, files in MAPPING.items():
        for dest_rel, src_rel in files.items():
            if check and dest_rel.startswith("assets/"):
                continue  # gerado, fora do Git
            dest = ROOT / "skills" / skill / dest_rel
            content = render(src_rel)
            if dest.is_file() and dest.read_text(encoding="utf-8") == content:
                continue
            stale.append(str(dest.relative_to(ROOT)))
            if not check:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(content, encoding="utf-8")
    if check and stale:
        print("Cópias desatualizadas (rode python3 tools/sync_skill_references.py):")
        print("\n".join(f"  {s}" for s in stale))
        return 1
    print(("Atualizadas: " + ", ".join(stale)) if stale else "Tudo em dia.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
