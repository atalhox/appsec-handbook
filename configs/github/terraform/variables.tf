variable "owner" {
  description = "Usuário ou organização dona dos repositórios."
  type        = string
}

variable "repositories" {
  description = "Repositórios gerenciados, pelo nome. Todos recebem o mesmo baseline de segurança."
  type = map(object({
    description = optional(string, "")
    visibility  = optional(string, "public") # public | private | internal
  }))
}

variable "require_pull_request" {
  description = "Exigir pull request para mudar a branch padrão. Deixe false se uma pessoa trabalha sozinha."
  type        = bool
  default     = false
}

variable "required_approvals" {
  description = "Número de aprovações exigidas no PR (só vale com require_pull_request = true)."
  type        = number
  default     = 1
}

variable "required_status_checks" {
  description = "Nomes dos checks do CI que precisam passar antes de mudar a branch padrão (ex.: \"Secret scan (gitleaks)\"). Lista vazia desliga a regra."
  type        = list(string)
  default     = []
}
