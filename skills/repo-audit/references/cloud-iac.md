<!-- Cópia gerada de guidelines/cloud-iac.md por tools/sync_skill_references.py. Não edite aqui. -->

# Nuvem e infraestrutura como código (IaC)

> Última revisão: 2026-12

Referências: [OWASP Secure Cloud Architecture Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.html), [OWASP Infrastructure as Code Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html), [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks), [AWS Well-Architected: Security Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html), [Google Cloud security best practices](https://cloud.google.com/security/best-practices), [Azure security best practices](https://learn.microsoft.com/azure/security/fundamentals/best-practices-and-patterns).

Configuração errada na nuvem (bucket público, IAM amplo, metadados expostos) está entre as causas mais comuns de vazamento. Containers e Kubernetes: [`configs/docker/`](https://github.com/atalhox/appsec-handbook/blob/main/configs/docker) e [`configs/kubernetes/`](https://github.com/atalhox/appsec-handbook/blob/main/configs/kubernetes).

## Faça

### Contas e identidade

- **Contas/projetos separados** por ambiente (dev, staging, prod) e, idealmente, por sistema. Organização com políticas de guarda (AWS SCPs, GCP Organization Policies, Azure Policy) que proíbem o que nunca deve acontecer: recursos públicos, regiões não usadas, desligar logs de auditoria.
- **Sem usuários IAM com chave de acesso fixa** para pessoas: SSO com MFA. Para workloads: roles/Workload Identity. Para CI: OIDC ([`configs/ci/README.md`](https://github.com/atalhox/appsec-handbook/blob/main/configs/ci/README.md)).
- **Menor privilégio:** políticas com ações e recursos específicos. Revise permissões não usadas periodicamente (IAM Access Analyzer, Policy Analyzer, Recommender).
- **Conta root/owner** com MFA de hardware, sem chaves de acesso, usada só para emergências e com alerta a cada login.

### Rede e dados

- **Storage privado por padrão:** S3 Block Public Access no nível da conta; GCS *public access prevention*; Azure *allow blob public access = false*. Compartilhe com URLs assinadas de curta duração.
- **Criptografia em repouso** com chaves gerenciadas (KMS) e, para dados sensíveis, chaves do cliente com rotação. TLS em trânsito, inclusive para o banco.
- **Banco e serviços internos sem IP público.** Acesso administrativo por bastion com SSO ou por túnel gerenciado (SSM Session Manager, IAP), nunca SSH aberto para `0.0.0.0/0`.
- **Egress controlado:** workloads só saem para destinos necessários (reduz exfiltração e SSRF).
- **Metadados da instância:** AWS IMDSv2 obrigatório (`http_tokens = "required"`, hop limit 1 para containers); GKE com Workload Identity (bloqueia o servidor de metadados do nó).
- **Backups** criptografados, em conta separada ou imutáveis (Object Lock/retention), com restauração testada.

### Detecção

- **Logs de auditoria** (CloudTrail, Cloud Audit Logs, Azure Activity Log) ligados em todas as contas e regiões, enviados para uma conta de logs separada, com retenção definida.
- **Detecção gerenciada** ligada: GuardDuty / Security Command Center / Defender for Cloud. Alertas roteados para quem responde.
- **Inventário e postura (CSPM):** saiba o que existe em cada conta. Recursos órfãos são superfície de ataque.

### Infraestrutura como código

- Toda mudança de infraestrutura passa por IaC revisada em PR. Mudanças manuais no console são exceção registrada.
- **Scanner de IaC no CI:** Trivy (`misconfig`), Checkov ou KICS. Falhe o build em achados altos.
- **`plan` no PR, `apply` só da branch protegida**, com credencial OIDC de escopo mínimo e aprovação de ambiente para produção.
- **State remoto** criptografado, com trava e acesso restrito: ele contém segredos ([`configs/github/terraform/`](https://github.com/atalhox/appsec-handbook/blob/main/configs/github/terraform)).
- **Segredos fora do código e do state** quando possível: referencie o gerenciador de segredos em vez de passar valores como variáveis.
- **Providers e módulos com versão fixada** e lockfile (`.terraform.lock.hcl`) versionado.
- **Detecção de drift:** `plan` agendado que alerta quando a nuvem diverge do código.

## Nunca faça

- Bucket, banco ou snapshot públicos "temporariamente".
- `"Action": "*"` e `"Resource": "*"` em políticas de aplicação ou de CI.
- Chaves de acesso de longa duração em CI, notebooks, `.env` de desenvolvedores ou imagens.
- Security group com `0.0.0.0/0` em portas de administração (22, 3389) ou de banco (5432, 3306, 6379, 27017).
- Desligar logs de auditoria para economizar.

## Exemplo: bucket S3 privado e IMDSv2 (Terraform)

```hcl
resource "aws_s3_bucket" "uploads" {
  bucket = "minha-app-uploads-prod"
}

resource "aws_s3_bucket_public_access_block" "uploads" {
  bucket                  = aws_s3_bucket.uploads.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "uploads" {
  bucket = aws_s3_bucket.uploads.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm     = "aws:kms"
      kms_master_key_id = aws_kms_key.data.arn
    }
    bucket_key_enabled = true
  }
}

resource "aws_launch_template" "app" {
  name_prefix = "app-"
  metadata_options {
    http_tokens                 = "required" # IMDSv2
    http_put_response_hop_limit = 1          # containers não alcançam os metadados do host
    http_endpoint               = "enabled"
  }
}
```

## Exemplo: role para o GitHub Actions via OIDC (Terraform, AWS)

```hcl
data "aws_iam_policy_document" "gha_trust" {
  statement {
    actions = ["sts:AssumeRoleWithWebIdentity"]
    principals {
      type        = "Federated"
      identifiers = [aws_iam_openid_connect_provider.github.arn]
    }
    condition {
      test     = "StringEquals"
      variable = "token.actions.githubusercontent.com:aud"
      values   = ["sts.amazonaws.com"]
    }
    # Restringe a um repositório E a um ambiente protegido. Nunca use "repo:org/*".
    condition {
      test     = "StringEquals"
      variable = "token.actions.githubusercontent.com:sub"
      values   = ["repo:minha-org/minha-app:environment:production"]
    }
  }
}
```
