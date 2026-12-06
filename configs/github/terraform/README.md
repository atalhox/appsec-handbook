# Baseline de segurança do GitHub em Terraform

> Última revisão: 2026-12

Aplica as mesmas proteções a vários repositórios com um comando. Referência: [provider `integrations/github`](https://registry.terraform.io/providers/integrations/github/latest/docs) (v6.13).

## O que é configurado

| Proteção | Recurso Terraform |
|---|---|
| Secret scanning + Push protection | `github_repository` → `security_and_analysis` |
| Dependabot alerts | `github_repository_vulnerability_alerts` |
| Dependabot security updates (PRs automáticos) | `github_repository_dependabot_security_updates` |
| Regra da branch padrão (sem apagar, sem force push, PR e status checks opcionais) | `github_repository_ruleset` |
| `GITHUB_TOKEN` só leitura por padrão; Actions não aprova PR | `github_workflow_repository_permissions` |
| Private vulnerability reporting | ⚠️ Sem recurso no provider. Use o comando abaixo |

## Pré-requisitos

- [Terraform](https://developer.hashicorp.com/terraform/install) ≥ 1.5 ou [OpenTofu](https://opentofu.org/).
- Um token do GitHub com permissão de **administração** nos repositórios. Prefira um *fine-grained token* com escopo só nos repositórios gerenciados e permissões **Administration: Read and write**. Guarde o token num gerenciador de segredos.

## Como usar

```bash
cd configs/github/terraform
cp terraform.tfvars.example terraform.tfvars   # ajuste owner e repositórios
export GITHUB_TOKEN="..."                      # nunca coloque o token em arquivo versionado

terraform init
terraform plan    # leia com atenção antes de aplicar
terraform apply
```

### Repositórios que já existem

Se o repositório já foi criado e configurado à mão (como o `appsec-handbook`), importe-o antes, para o Terraform não tentar recriá-lo:

```bash
cp imports.tf.example imports.tf   # ajuste nomes e o ID do ruleset
terraform plan                      # deve mostrar "import", não "create"
terraform apply
```

> **Atenção:** o `github_repository` passa a controlar o repositório inteiro. Campos que não estão no código (como `has_wiki` e `has_projects`) podem voltar ao valor padrão do provider. Revise o `plan`, e acrescente esses campos em `main.tf` se quiser manter os valores atuais.

### Private vulnerability reporting

```bash
gh api -X PUT repos/<owner>/<repo>/private-vulnerability-reporting
```

### Status checks obrigatórios

Preencha `required_status_checks` com os nomes exatos dos jobs (como aparecem na aba *Checks* do PR); o exemplo traz a lista deste repositório. Com a lista preenchida, nada entra na branch padrão sem passar no CI, inclusive push direto: mudanças passam a entrar só por PR.

- Os checks são exigidos **do app GitHub Actions** (`status_checks_integration_id = 15368`), para que outro app ou um status criado pela API com o mesmo nome não libere o merge.
- A branch do PR precisa estar atualizada com a `main` antes do merge (`strict_required_status_checks_policy`). O Dependabot faz o rebase sozinho.
- Ao renomear um job (ou um arquivo de uma matriz), atualize a lista no mesmo PR: um check que nunca roda bloqueia todos os merges.
- Deixe de fora checks que dependem de terceiros (como o de links externos).

## Estado (state)

O arquivo `terraform.tfstate` pode conter dados sensíveis e **não deve ser commitado** (já está no `.gitignore`). Para uso em time, guarde o state num backend remoto com criptografia e trava. Há exemplos para HCP Terraform, S3 (trava nativa com `use_lockfile`) e GCS em [`backend.tf.example`](backend.tf.example).

## Rodando no CI

Prefira rodar `plan` em todo PR e `apply` só na `main`, com o token guardado nos *secrets* do GitHub Actions ou, melhor ainda, um GitHub App com permissões mínimas.
