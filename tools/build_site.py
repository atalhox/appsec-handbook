"""Monta docs/ (gerado, fora do Git) a partir do conteúdo do repositório e roda o MkDocs.

Uso: python3 tools/build_site.py [--serve]
"""
import pathlib
import posixpath
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DIRS = ["standards", "guidelines", "checklists", "templates", "configs", "skills"]
FILES = ["README.md", "AGENTS.md", "SECURITY.md", "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "LICENSE-docs"]

shutil.rmtree(DOCS, ignore_errors=True)
DOCS.mkdir()
for d in DIRS:
    shutil.copytree(ROOT / d, DOCS / d, ignore=shutil.ignore_patterns("node_modules", "references", "assets"))
for f in FILES:
    shutil.copy2(ROOT / f, DOCS / ("index.md" if f == "README.md" else f))

# Links para arquivos que não vão para o site (workflows, scripts, mkdocs.yml)
# viram links para o GitHub.
REPO = "https://github.com/atalhox/appsec-handbook/blob/main"
LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s#]+)(#[^)\s]*)?\)")
for md in DOCS.rglob("*.md"):
    rel_doc = md.relative_to(DOCS)
    rel_repo = pathlib.Path("README.md") if str(rel_doc) == "index.md" else rel_doc

    def fix(m: "re.Match[str]", md: pathlib.Path = md, rel_repo: pathlib.Path = rel_repo) -> str:
        target, frag = m.group(1), m.group(2) or ""
        if target.endswith("/") and (md.parent / target / "README.md").is_file():
            return f"]({target}README.md{frag})"  # pasta → README.md da pasta
        if (md.parent / target).exists():
            return m.group(0)
        repo_path = posixpath.normpath(posixpath.join(rel_repo.parent.as_posix(), target))
        return f"]({REPO}/{repo_path}{frag})"

    md.write_text(LINK.sub(fix, md.read_text(encoding="utf-8")), encoding="utf-8")

cmd = ["mkdocs", "serve"] if "--serve" in sys.argv else ["mkdocs", "build", "--strict"]
sys.exit(subprocess.call(cmd, cwd=ROOT))
