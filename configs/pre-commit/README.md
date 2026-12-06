# Pre-commit

> Última revisão: 2026-12

Bloqueia segredos e erros comuns **antes** do commit. Não substitui o scan no CI, pois hooks locais podem ser pulados com `--no-verify`.

```bash
pip install pre-commit
cp configs/pre-commit/.pre-commit-config.yaml ./
pre-commit install
pre-commit run --all-files
pre-commit autoupdate --freeze   # atualiza os hooks e mantém a fixação por SHA
```

## Falso positivo do gitleaks?

Adicione um `.gitleaksignore` com o *fingerprint* mostrado no relatório, ou o comentário `gitleaks:allow` na linha. Documente o motivo no PR.
