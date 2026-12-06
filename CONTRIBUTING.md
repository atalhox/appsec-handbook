# Contribuindo

Obrigado por ajudar a manter este baseline correto. Gente e agentes de IA copiam estes arquivos para outros projetos: uma recomendação errada aqui se espalha.

## Antes de começar

- **Problema sensível** (segredo exposto, configuração de exemplo que abre uma falha): use o reporte privado, como explica o [`SECURITY.md`](SECURITY.md). Não abra issue pública.
- **Correção ou conteúdo novo:** abra uma issue com o [modelo](https://github.com/atalhox/appsec-handbook/issues/new/choose) ou vá direto para o PR se for pequeno.

## Regras de conteúdo

1. **Um tema por arquivo**, em pt-BR, com termos técnicos em inglês quando forem o padrão da área.
2. **Prescritivo:** seções *Faça* e *Nunca faça*, com pelo menos um exemplo de código.
3. **Fonte oficial com versão** no topo do arquivo (OWASP, NIST, CWE, RFC, documentação do fornecedor). Nada de blog como fonte principal.
4. **Linha de revisão:** todo arquivo de conteúdo tem, logo abaixo do título, `> Última revisão: AAAA-MM`. Atualize quando mudar o conteúdo ou reconferir as fontes.
5. **Exemplos seguros por padrão:** fixe versões (actions por SHA, imagens por versão/digest, hooks por SHA), falhe fechado e não deixe placeholders que funcionem de forma insegura se copiados sem mudança.
6. **Nunca** inclua segredos reais (nem "de teste"), nomes de sistemas internos ou vulnerabilidades não corrigidas.

## Fluxo

```bash
git switch -c minha-mudanca
# edite
python3 tools/sync_skill_references.py   # se mudou um guia usado por alguma skill
pre-commit run --all-files               # gitleaks e checagens básicas
markdownlint-cli2 "**/*.md"
git commit -m "Explica o que mudou e por quê"
```

No PR, preencha o checklist do modelo. O workflow [`validate`](.github/workflows/validate.yml) roda markdownlint, verificação de links, actionlint, zizmor, `terraform validate`, hadolint, kubeconform, ruff, `tsc` e as checagens das skills. Ele precisa passar.

Registre a mudança na seção `Não lançado` do [`CHANGELOG.md`](CHANGELOG.md).

## Onde cada coisa fica

| Pasta | Conteúdo |
|---|---|
| `standards/` | Padrões externos resumidos e traduzidos em ações |
| `guidelines/` | Como fazemos, por tema |
| `configs/` | Arquivos prontos para copiar, validados no CI |
| `checklists/`, `templates/` | Listas e modelos para usar em projetos |
| `skills/` | Agent Skills. `references/` e `assets/` são cópias geradas: não edite |
| `tools/` | Scripts de manutenção do repositório |

Ao criar um arquivo, inclua-o no `README.md` da pasta e na navegação do [`mkdocs.yml`](mkdocs.yml).

## Releases

Usamos versões por data: `vAAAA.MM.N` (ex.: `v2026.12.0`). A cada release, a seção `Não lançado` do `CHANGELOG.md` vira a versão, e uma tag e um GitHub Release são criados. Projetos que copiam arquivos podem comparar as versões para saber o que atualizar.

## Revisão periódica

Um workflow trimestral ([`review-reminder.yml`](.github/workflows/review-reminder.yml)) abre uma issue listando os arquivos com revisão mais antiga que seis meses e as fontes a reconferir (CWE Top 25, OWASP Top 10, ASVS, Agentic/LLM Top 10, SHAs e versões).
