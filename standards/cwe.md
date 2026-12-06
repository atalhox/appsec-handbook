# CWE: fraquezas mais relevantes para aplicações web

> Última revisão: 2026-12

Fontes: [CWE Top 25](https://cwe.mitre.org/top25/) (confira a edição mais recente para o ranking) e [catálogo CWE](https://cwe.mitre.org/).

Scanners (Semgrep, CodeQL, SonarQube) classificam achados por CWE. Use esta tabela para saber onde está a orientação correspondente.

| CWE | Fraqueza | Onde ver |
|---|---|---|
| CWE-79 | Cross-site Scripting (XSS) | [input-validation](../guidelines/input-validation.md) |
| CWE-89 | SQL Injection | [input-validation](../guidelines/input-validation.md) |
| CWE-78 / CWE-77 | Injeção de comando de SO | [input-validation](../guidelines/input-validation.md) |
| CWE-94 | Injeção de código | [input-validation](../guidelines/input-validation.md) |
| CWE-22 | Path Traversal | [input-validation](../guidelines/input-validation.md) |
| CWE-352 | CSRF | [authentication](../guidelines/authentication.md) |
| CWE-434 | Upload irrestrito de arquivos | [input-validation](../guidelines/input-validation.md) |
| CWE-502 | Desserialização de dados não confiáveis | [input-validation](../guidelines/input-validation.md) |
| CWE-918 | SSRF | [input-validation](../guidelines/input-validation.md) |
| CWE-862 / CWE-863 | Autorização ausente ou incorreta | [authorization](../guidelines/authorization.md) |
| CWE-287 / CWE-306 | Autenticação incorreta ou ausente | [authentication](../guidelines/authentication.md) |
| CWE-269 | Gerenciamento inadequado de privilégios | [authorization](../guidelines/authorization.md) |
| CWE-798 | Credenciais hard-coded | [secrets-management](../guidelines/secrets-management.md) |
| CWE-200 | Exposição de informação sensível | [data-privacy](../guidelines/data-privacy.md) |
| CWE-532 | Informação sensível em logs | [logging-monitoring](../guidelines/logging-monitoring.md) |
| CWE-327 / CWE-328 | Criptografia ou hash fracos | [cryptography](../guidelines/cryptography.md) |
| CWE-400 / CWE-770 | Consumo descontrolado de recursos | [owasp-api-top10](owasp-api-top10.md) |
| CWE-1104 | Uso de componentes sem manutenção | [dependencies](../guidelines/dependencies.md) |
| CWE-601 | Open redirect | [input-validation](../guidelines/input-validation.md) |
| CWE-611 | XML External Entities (XXE) | [input-validation](../guidelines/input-validation.md) |
| CWE-1336 | Server-side template injection (SSTI) | [input-validation](../guidelines/input-validation.md) |
| CWE-915 | Mass assignment | [authorization](../guidelines/authorization.md), [input-validation](../guidelines/input-validation.md) |
| CWE-639 | Bypass de autorização por chave controlada pelo usuário (IDOR) | [authorization](../guidelines/authorization.md) |
| CWE-384 | Session fixation | [authentication](../guidelines/authentication.md) |
| CWE-307 | Sem limite de tentativas de autenticação | [authentication](../guidelines/authentication.md) |
| CWE-345 / CWE-347 | Verificação de autenticidade ou assinatura ausente (webhooks, JWT) | [api-security](../guidelines/api-security.md), [cryptography](../guidelines/cryptography.md) |
| CWE-209 | Mensagem de erro com informação sensível | [error-handling](../guidelines/error-handling.md) |
| CWE-636 / CWE-755 | Falha aberta / tratamento incorreto de exceções | [error-handling](../guidelines/error-handling.md) |
| CWE-1333 | ReDoS (expressão regular com backtracking exponencial) | [input-validation](../guidelines/input-validation.md) |
| CWE-1321 | Prototype pollution | [input-validation](../guidelines/input-validation.md) |
| CWE-284 / CWE-732 | Permissões amplas em recursos de nuvem | [cloud-iac](../guidelines/cloud-iac.md) |
| CWE-1427 | Neutralização inadequada de entrada usada em prompts de LLM (prompt injection) | [ai-agents](../guidelines/ai-agents.md), [owasp-llm-top10](owasp-llm-top10.md) |
