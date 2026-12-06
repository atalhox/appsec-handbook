# Baseline de segurança do GitHub em Terraform

Aplica as mesmas proteções a vários repositórios com um comando. Referência: [provider `integrations/github`](https://registry.terraform.io/providers/integrations/github/latest/docs) (v6.13).

## O que é configurado

| Proteção | Recurso Terraform |
|---|---|
| Secret scanning + Push protection | `github_repository` → `security_and_analysis` |
| Dependabot alerts | `github_repository_vulnerability_alerts` |
| Dependabot security updates (PRs automáticos) | `github_repository_dependabot_security_updates` |
| Regra da branch padrão (sem apagar, sem force push, PR opcional) | `github_repository_ruleset` |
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

## Estado (state)

O arquivo `terraform.tfstate` pode conter dados sensíveis e **não deve ser commitado** (já está no `.gitignore`). Para uso em time, guarde o state num backend remoto com criptografia e trava, como HCP Terraform, S3 com DynamoDB ou GCS.

## Rodando no CI

Prefira rodar `plan` em todo PR e `apply` só na `main`, com o token guardado nos *secrets* do GitHub Actions ou, melhor ainda, um GitHub App com permissões mínimas.
