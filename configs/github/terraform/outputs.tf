output "repositories" {
  description = "URL dos repositórios gerenciados."
  value       = { for name, repo in github_repository.this : name => repo.html_url }
}

output "rulesets" {
  description = "ID da regra da branch padrão em cada repositório."
  value       = { for name, rs in github_repository_ruleset.default_branch : name => rs.ruleset_id }
}
