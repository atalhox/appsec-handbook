<!-- Cópia gerada de standards/owasp-top10.md por tools/sync_skill_references.py. Não edite aqui. -->

# OWASP Top 10:2025

> Última revisão: 2026-12

Fonte: <https://owasp.org/Top10/>. Confira a versão oficial antes de citar números.

## A01: Broken Access Control

Usuário acessa dados ou funções que não deveria (IDOR, escalada de privilégio, CORS mal configurado, SSRF).

- Negue por padrão. Verifique autorização **no servidor**, em toda requisição e por objeto.
- Filtre consultas pelo dono: `WHERE id = ? AND owner_id = ?`.
- Teste com dois usuários diferentes tentando acessar os recursos um do outro.
- Ver [`guidelines/authorization.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/authorization.md).

## A02: Security Misconfiguration

Defaults inseguros, debug ligado, headers ausentes, buckets públicos, permissões amplas na nuvem.

- Infra como código, revisada em PR. Ambientes idênticos com segredos diferentes.
- Headers de segurança: [`configs/http-headers/`](https://github.com/atalhox/appsec-handbook/blob/main/configs/http-headers).
- Desative funcionalidades, contas e portas não usadas.
- Nuvem e IaC: [`guidelines/cloud-iac.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/cloud-iac.md).

## A03: Software Supply Chain Failures

Dependências vulneráveis ou maliciosas, build comprometido, actions de CI não fixadas.

- Lockfile, SCA no CI (Dependabot/Renovate, `npm audit`, `pip-audit`, Trivy).
- Fixe actions por SHA. Gere SBOM. Assine artefatos quando possível.
- Ver [`guidelines/dependencies.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/dependencies.md).

## A04: Cryptographic Failures

Dados sensíveis sem criptografia, algoritmos fracos, chaves mal guardadas.

- TLS 1.2+ em tudo. Senhas com Argon2id. AES-GCM ou ChaCha20-Poly1305 para dados em repouso.
- Ver [`guidelines/cryptography.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/cryptography.md).

## A05: Injection

SQL, NoSQL, comandos de SO, LDAP, XSS, template injection.

- Queries parametrizadas, escape automático de templates, APIs com lista de argumentos.
- Validação com schema e allowlist. Ver [`guidelines/input-validation.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/input-validation.md).

## A06: Insecure Design

Falhas de lógica de negócio que nenhum código bem escrito corrige: falta de rate limit, fluxos abusáveis.

- Threat model para features novas: [`templates/threat-model.md`](https://github.com/atalhox/appsec-handbook/blob/main/templates/threat-model.md).
- Casos de abuso nos critérios de aceite, transformados em testes: [`guidelines/security-testing.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/security-testing.md).

## A07: Authentication Failures

Credential stuffing, senhas fracas, sessão que não expira, MFA ausente.

- MFA, rate limit em login, verificação contra senhas vazadas, sessão com expiração.
- Ver [`guidelines/authentication.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/authentication.md).

## A08: Software or Data Integrity Failures

Desserialização insegura, atualizações sem assinatura, CI/CD que aceita código não verificado.

- Nunca desserialize dados não confiáveis com formatos que executam código (pickle, Java serialization).
- Proteção de branch, revisão obrigatória, verificação de assinatura.

## A09: Security Logging & Alerting Failures

Ataques passam despercebidos por falta de log ou alerta.

- Log de eventos de segurança (login, falhas de autorização, mudanças de permissão) **com alerta**.
- Ver [`guidelines/logging-monitoring.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/logging-monitoring.md).

## A10: Mishandling of Exceptional Conditions

Erros mal tratados que vazam informação ou deixam o sistema aberto (fail open).

- Falhe fechado. Trate exceções de forma explícita. Mensagens genéricas para o usuário.
- Teste os caminhos de erro: timeouts, respostas malformadas, falta de recursos.
- Ver [`guidelines/error-handling.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/error-handling.md).
