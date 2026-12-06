"""Lista arquivos de conteúdo com revisão vencida ou sem a linha de revisão.

Procura `> Última revisão: AAAA-MM` logo após o título. Imprime um relatório em
Markdown (usado pelo workflow review-reminder.yml para abrir uma issue).

Uso: python3 tools/review_report.py [--months 6]
Sai com 0 sempre; a saída vazia significa que está tudo em dia.
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATTERNS = ["standards/*.md", "guidelines/*.md", "checklists/*.md", "templates/*.md", "configs/**/README.md", "AGENTS.md", "SECURITY.md"]
REVIEW = re.compile(r"^> Última revisão: (\d{4})-(\d{2})\s*$", re.MULTILINE)

SOURCES = """\
Fontes para reconferir nesta revisão:

- [ ] OWASP Top 10 (edição atual) e API Security Top 10
- [ ] OWASP Top 10 for LLM Applications e for Agentic Applications
- [ ] OWASP ASVS (versão e IDs de requisito)
- [ ] CWE Top 25 (edição mais recente)
- [ ] NIST SP 800-63B, SP 800-61, SSDF
- [ ] Especificação do MCP (security best practices)
- [ ] Versões e SHAs fixados em `configs/` e `.github/workflows/` (Dependabot cobre a maioria; confira gitleaks, actionlint e kubeconform, que são fixados por SHA-256)
- [ ] Provider `integrations/github` do Terraform (recursos novos, como private vulnerability reporting)
"""


def months_between(year: int, month: int, today: dt.date) -> int:
    return (today.year - year) * 12 + (today.month - month)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--months", type=int, default=6)
    args = ap.parse_args()
    today = dt.datetime.now(dt.UTC).date()

    stale: list[tuple[str, str]] = []
    missing: list[str] = []
    for pattern in PATTERNS:
        for path in sorted(ROOT.glob(pattern)):
            rel = str(path.relative_to(ROOT))
            m = REVIEW.search(path.read_text(encoding="utf-8"))
            if not m:
                missing.append(rel)
            elif months_between(int(m.group(1)), int(m.group(2)), today) >= args.months:
                stale.append((rel, f"{m.group(1)}-{m.group(2)}"))

    if not stale and not missing:
        return
    print(f"Revisão trimestral do handbook ({today.isoformat()}).\n")
    if stale:
        print(f"Arquivos com revisão há {args.months} meses ou mais:\n")
        for rel, when in stale:
            print(f"- [ ] `{rel}` (última revisão: {when})")
        print()
    if missing:
        print("Arquivos sem a linha `> Última revisão:`:\n")
        for rel in missing:
            print(f"- [ ] `{rel}`")
        print()
    print(SOURCES)


if __name__ == "__main__":
    main()
