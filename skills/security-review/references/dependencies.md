<!-- Cópia gerada de guidelines/dependencies.md por tools/sync_skill_references.py. Não edite aqui. -->

# Dependências e supply chain

> Última revisão: 2026-12

Referências: [OWASP Top 10:2025 A03](https://owasp.org/Top10/), [SLSA](https://slsa.dev/), [OpenSSF Scorecard](https://scorecard.dev/), [NIST SSDF](https://csrc.nist.gov/projects/ssdf).

## Faça

- **Lockfile sempre versionado** (`package-lock.json`, `pnpm-lock.yaml`, `poetry.lock`, `uv.lock`). No CI, instale de forma reprodutível: `npm ci`, `pnpm install --frozen-lockfile`, `uv sync --locked`.
- **Antes de adicionar um pacote:** ele é necessário? É mantido? Quantos downloads tem? O nome está exato (typosquatting, *slopsquatting* de nomes inventados por IA)? Confira o [Scorecard](https://scorecard.dev/).
- **Atualizações automáticas** com Dependabot ou Renovate ([`configs/ci/dependabot.yml`](https://github.com/atalhox/appsec-handbook/blob/main/configs/ci/dependabot.yml)). Use um *cooldown* de pelo menos 7 dias antes de adotar versões novas, para evitar pacotes comprometidos recém-publicados (a regra `dependabot-missing-cooldown` do Semgrep `p/default` exige 7).
- **SCA no CI:** `npm audit`, `pip-audit`, `osv-scanner` e Trivy. Falhe o build em vulnerabilidade crítica ou alta com correção disponível.
- **Scripts de instalação:** desabilite quando possível (`npm config set ignore-scripts true`, ou `onlyBuiltDependencies` no pnpm).
- **GitHub Actions:**
  - Fixe actions de terceiros por **SHA completo**, não por tag.
  - `permissions:` mínimas no workflow (padrão `contents: read`).
  - Nunca use `pull_request_target` com checkout do código do PR.
  - Não interpole `${{ github.event.* }}` direto em `run:`. Passe por `env:`.
- **SBOM** (CycloneDX ou SPDX) gerado no build e guardado com o artefato.
- **Imagens base** fixas por digest e atualizadas com frequência.
- **Assinatura e proveniência:** Sigstore/cosign e attestations do GitHub para os artefatos que você publica.

## Nunca faça

- `curl https://... | sh` em scripts, Dockerfiles ou CI.
- Instalar pacotes de registries ou URLs não confiáveis.
- Ignorar alertas de vulnerabilidade sem registrar a justificativa e a data de revisão.
- Deixar o registry interno sem escopo (`@empresa/`), o que permite *dependency confusion*.

## Exemplo: interpolação segura no GitHub Actions

```yaml
# ❌ Injeção de comando via título do PR
- run: echo "${{ github.event.pull_request.title }}"

# ✅
- env:
    TITLE: ${{ github.event.pull_request.title }}
  run: echo "$TITLE"
```
