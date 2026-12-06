terraform {
  required_version = ">= 1.5.0" # necessário para blocos import

  required_providers {
    github = {
      source  = "integrations/github"
      version = "~> 6.13"
    }
  }
}

# Autenticação: defina a variável de ambiente GITHUB_TOKEN (nunca escreva o token aqui).
# O token precisa de permissão de administração nos repositórios gerenciados.
provider "github" {
  owner = var.owner
}
