# Baseline de segurança para repositórios GitHub.
# Docs do provider: https://registry.terraform.io/providers/integrations/github/latest/docs

resource "github_repository" "this" {
  for_each = var.repositories

  name        = each.key
  description = each.value.description
  visibility  = each.value.visibility

  # Arquiva em vez de apagar se o recurso sair do Terraform.
  archive_on_destroy = true

  # Busca de segredos e bloqueio no push.
  # Em repositórios privados isso exige GitHub Secret Protection (licença paga).
  security_and_analysis {
    secret_scanning {
      status = "enabled"
    }
    secret_scanning_push_protection {
      status = "enabled"
    }
  }

  lifecycle {
    prevent_destroy = true
  }
}

# Dependabot alerts (o Dependency graph já vem ligado em repositórios públicos).
resource "github_repository_vulnerability_alerts" "this" {
  for_each = var.repositories

  repository = github_repository.this[each.key].name
  enabled    = true
}

# Dependabot security updates: abre PRs automáticos para corrigir alertas.
resource "github_repository_dependabot_security_updates" "this" {
  for_each = var.repositories

  repository = github_repository.this[each.key].name
  enabled    = true

  depends_on = [github_repository_vulnerability_alerts.this]
}

# Regra da branch padrão: impede apagar a branch e reescrever o histórico.
resource "github_repository_ruleset" "default_branch" {
  for_each = var.repositories

  name        = "Proteger main"
  repository  = github_repository.this[each.key].name
  target      = "branch"
  enforcement = "active"

  conditions {
    ref_name {
      include = ["~DEFAULT_BRANCH"]
      exclude = []
    }
  }

  rules {
    deletion         = true # Restrict deletions
    non_fast_forward = true # Block force pushes

    dynamic "pull_request" {
      for_each = var.require_pull_request ? [1] : []
      content {
        required_approving_review_count   = var.required_approvals
        dismiss_stale_reviews_on_push     = true
        require_last_push_approval        = true
        required_review_thread_resolution = true
      }
    }
  }
}

# Private vulnerability reporting não tem recurso no provider (v6.13).
# Ligue uma vez por repositório com o GitHub CLI (ver README.md):
#   gh api -X PUT repos/<owner>/<repo>/private-vulnerability-reporting
