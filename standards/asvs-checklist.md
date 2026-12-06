# OWASP ASVS 5.0: checklist resumido

Fonte: <https://owasp.org/www-project-application-security-verification-standard/> (versão 5.0, maio de 2025).

O ASVS define requisitos **verificáveis** em três níveis:

- **L1:** mínimo para qualquer aplicação.
- **L2:** aplicações com dados sensíveis (o padrão recomendado para a maioria).
- **L3:** aplicações críticas (finanças, saúde, infraestrutura).

Este é um resumo prático, não substitui o documento oficial. Para auditoria, use os IDs oficiais de requisito da versão 5.0.

## Codificação e sanitização
- [ ] Saída codificada de acordo com o contexto (HTML, atributo, JS, URL, CSS).
- [ ] Queries parametrizadas em todos os acessos a banco.
- [ ] Nenhuma chamada a interpretador (shell, eval) com entrada externa.

## Validação e lógica de negócio
- [ ] Validação no servidor com allowlist e schema.
- [ ] Limites de negócio aplicados (quantidades, valores, frequência).
- [ ] Fluxos sensíveis protegidos contra automação e abuso.

## Segurança de front-end web
- [ ] CSP restritiva, HSTS, `X-Content-Type-Options: nosniff`, `frame-ancestors`.
- [ ] Cookies com `Secure`, `HttpOnly` e `SameSite`.
- [ ] Proteção contra CSRF em requisições que mudam estado.

## API e web service
- [ ] Métodos HTTP restritos ao necessário.
- [ ] CORS com allowlist de origens.
- [ ] Limites de tamanho e de taxa.

## Upload e arquivos
- [ ] Tamanho máximo, validação de tipo pelo conteúdo, nome gerado pelo servidor.
- [ ] Arquivos fora da raiz pública e servidos com `Content-Disposition` adequado.

## Autenticação
- [ ] Senhas com no mínimo 8 caracteres (15 sem MFA, conforme NIST SP 800-63B), sem regras de composição arbitrárias e checadas contra listas de senhas vazadas.
- [ ] Hash com Argon2id, scrypt ou bcrypt.
- [ ] MFA disponível (obrigatório em L2+ para contas privilegiadas).
- [ ] Rate limit e proteção contra credential stuffing.

## Sessão
- [ ] Token de sessão gerado com CSPRNG e com pelo menos 128 bits de entropia.
- [ ] Sessão renovada após login e invalidada no logout.
- [ ] Expiração por inatividade e absoluta.

## Autorização
- [ ] Negação por padrão.
- [ ] Checagem por objeto e por campo.
- [ ] Ações administrativas com reautenticação ou MFA.

## Tokens (JWT etc.)
- [ ] Algoritmo fixado no servidor (nunca `alg: none`).
- [ ] `exp`, `iss` e `aud` validados.

## OAuth / OIDC
- [ ] Authorization Code + PKCE. Nada de Implicit flow.
- [ ] `redirect_uri` com correspondência exata.
- [ ] Parâmetros `state` e `nonce` validados.

## Comunicação segura
- [ ] TLS 1.2+ (preferir 1.3) em todas as conexões, inclusive internas.
- [ ] Certificados validados (nada de `verify=False`).

## Configuração
- [ ] Debug desligado, erros genéricos, headers de versão removidos.
- [ ] Segredos em gerenciador, nunca no código ou na imagem.
- [ ] Dependências sem vulnerabilidades críticas conhecidas.

## Criptografia
- [ ] Apenas algoritmos aprovados (ver [`guidelines/cryptography.md`](../guidelines/cryptography.md)).
- [ ] Chaves com rotação e acesso controlado (KMS/HSM).

## Proteção de dados
- [ ] Dados sensíveis classificados e minimizados.
- [ ] Nada sensível em URLs, logs ou cache do navegador.

## Logs e erros
- [ ] Eventos de segurança registrados com contexto, sem dados sensíveis.
- [ ] Logs protegidos contra adulteração e com retenção definida.
