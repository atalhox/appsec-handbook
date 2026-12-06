<!-- Cópia gerada de standards/asvs-checklist.md por tools/sync_skill_references.py. Não edite aqui. -->

# OWASP ASVS 5.0: checklist resumido

> Última revisão: 2026-12

Fonte: <https://owasp.org/www-project-application-security-verification-standard/> (versão 5.0.0, maio de 2025). Texto oficial e requisitos em <https://github.com/OWASP/ASVS/tree/master/5.0>.

O ASVS define requisitos **verificáveis** em três níveis:

- **L1:** mínimo para qualquer aplicação.
- **L2:** aplicações com dados sensíveis (o padrão recomendado para a maioria).
- **L3:** aplicações críticas (finanças, saúde, infraestrutura).

Este é um resumo prático, não substitui o documento oficial. Cada item traz os **IDs oficiais** da versão 5.0 que ele cobre (no formato do ASVS, `v5.0.0-<capítulo>.<seção>.<requisito>`; aqui abreviado como `1.2.4`) e o **menor nível** entre eles. Para auditoria, verifique cada requisito no texto oficial: o resumo junta vários requisitos numa linha e omite detalhes.

## V1 Codificação e sanitização

- [ ] Saída codificada de acordo com o contexto (HTML, atributo, JS/JSON, URL, CSS). `1.2.1` `1.2.2` `1.2.3` · L1
- [ ] Queries parametrizadas ou ORM em todos os acessos a banco (SQL, NoSQL, HQL, Cypher). `1.2.4` · L1
- [ ] Nenhuma chamada a shell com entrada externa; comandos com lista de argumentos. `1.2.5` · L1
- [ ] Nada de `eval` ou execução dinâmica de código (SpEL, `new Function`). `1.3.2` · L1
- [ ] HTML vindo de editores ricos sanitizado com biblioteca consolidada (DOMPurify). `1.3.1` · L1
- [ ] SSRF: URLs buscadas pelo servidor validadas contra allowlist. `1.3.6` · L2
- [ ] Templates nunca montados com entrada do usuário (SSTI). `1.3.7` · L2
- [ ] Parsers XML sem entidades externas (XXE). `1.5.1` · L1
- [ ] Desserialização de dados não confiáveis só com allowlist de tipos (ou JSON + schema). `1.5.2` · L2
- [ ] Regex sem backtracking exponencial (ReDoS). `1.3.12` · L3

## V2 Validação e lógica de negócio

- [ ] Regras de validação documentadas e aplicadas no servidor, com allowlist e schema. `2.1.1` `2.2.1` `2.2.2` · L1
- [ ] Fluxos de negócio executados na ordem esperada, sem pular etapas. `2.3.1` · L1
- [ ] Limites de negócio documentados e aplicados (quantidades, valores, frequência). `2.1.3` `2.3.2` · L2
- [ ] Operações de negócio atômicas (transação) e com trava para recursos limitados. `2.3.3` `2.3.4` · L2
- [ ] Controles anti-automação em funções abusáveis. `2.4.1` · L2

## V3 Segurança de front-end web

- [ ] Cookies com `Secure` e prefixo `__Host-`/`__Secure-`. `3.3.1` `3.3.3` · L1
- [ ] Cookies de sessão com `HttpOnly` e `SameSite` adequado. `3.3.2` `3.3.4` · L2
- [ ] HSTS em todas as respostas. `3.4.1` · L1
- [ ] CORS com origem fixa ou allowlist (nunca refletir qualquer `Origin`). `3.4.2` · L1
- [ ] CSP restritiva, `nosniff`, `Referrer-Policy` e `frame-ancestors`. `3.4.3` `3.4.4` `3.4.5` `3.4.6` · L2
- [ ] Proteção contra CSRF em funcionalidades sensíveis; nada sensível via `GET`. `3.5.1` `3.5.2` `3.5.3` · L1
- [ ] Redirecionamento automático só para destinos em allowlist (open redirect). `3.7.2` · L2

## V4 API e web service

- [ ] `Content-Type` correto em toda resposta com corpo. `4.1.1` · L1
- [ ] Headers setados por proxies (ex.: `X-Forwarded-For`) não são falsificáveis pelo cliente. `4.1.3` · L2
- [ ] GraphQL com limite de profundidade/custo ou allowlist, e introspecção desligada em produção. `4.3.1` `4.3.2` · L2
- [ ] WebSocket só sobre TLS (WSS), com checagem de `Origin` no handshake. `4.4.1` `4.4.2` · L1

## V5 Arquivos

- [ ] Tamanho máximo e tipo validado pelo conteúdo e pela extensão. `5.2.1` `5.2.2` · L1
- [ ] Arquivos enviados nunca executados pelo servidor; nomes gerados pelo servidor. `5.3.1` `5.3.2` · L1
- [ ] Arquivos compactados checados contra tamanho descompactado (zip bomb). `5.2.3` · L2
- [ ] Nome do arquivo servido com `Content-Disposition` codificado; antivírus para fontes não confiáveis. `5.4.1` `5.4.2` `5.4.3` · L2

## V6 Autenticação

- [ ] Rate limit e proteção contra credential stuffing, documentados. `6.1.1` `6.3.1` · L1
- [ ] Senhas com no mínimo 8 caracteres (15 recomendados), qualquer composição, colar permitido. `6.2.1` `6.2.5` `6.2.7` · L1
- [ ] Senhas checadas contra as mais comuns e contra vazadas. `6.2.4` `6.2.12` · L1
- [ ] Senhas de até 64+ caracteres aceitas e sem troca periódica obrigatória. `6.2.9` `6.2.10` · L2
- [ ] Sem contas padrão (`admin`, `root`) e sem perguntas secretas. `6.3.2` `6.4.2` · L1
- [ ] MFA (ou combinação de fatores) disponível. `6.3.3` · L2
- [ ] Reset de senha seguro, sem contornar o MFA. `6.4.3` · L2
- [ ] Assinatura de asserções de identidade (JWT, SAML) sempre verificada. `6.8.2` · L2

## V7 Sessão

- [ ] Sessão verificada no servidor; token gerado com CSPRNG. `7.2.1` `7.2.3` · L1
- [ ] Nova sessão a cada autenticação; a anterior é encerrada. `7.2.4` · L1
- [ ] Logout e expiração invalidam a sessão no servidor; conta desativada encerra todas as sessões. `7.4.1` `7.4.2` · L1
- [ ] Expiração por inatividade e absoluta. `7.3.1` `7.3.2` · L2
- [ ] Reautenticação para mudar atributos sensíveis da conta. `7.5.1` · L2

## V8 Autorização

- [ ] Regras de acesso por função e por dado documentadas. `8.1.1` · L1
- [ ] Acesso por função e por objeto restrito a permissões explícitas (BOLA/IDOR). `8.2.1` `8.2.2` · L1
- [ ] Autorização aplicada no servidor, nunca só no cliente. `8.3.1` · L1
- [ ] Acesso por campo restrito (mass assignment, vazamento de campos). `8.2.3` · L2
- [ ] Isolamento entre tenants. `8.4.1` · L2

## V9 Tokens autocontidos (JWT etc.)

- [ ] Assinatura validada antes de usar o conteúdo; algoritmos em allowlist (nunca `none`). `9.1.1` `9.1.2` · L1
- [ ] Chaves de verificação de fontes pré-configuradas (não do header `jku`/`x5u`). `9.1.3` · L1
- [ ] `exp`/`nbf` validados. `9.2.1` · L1
- [ ] Tipo e público (`aud`) do token validados. `9.2.2` `9.2.3` · L2

## V10 OAuth e OIDC

- [ ] `redirect_uri` com correspondência exata; código de autorização de uso único e curto. `10.4.1` `10.4.2` `10.4.3` · L1
- [ ] PKCE no fluxo de código. `10.4.6` · L2
- [ ] Proteção contra CSRF no cliente (`state`/PKCE) e contra mix-up. `10.2.1` `10.2.2` · L2
- [ ] `nonce` e `aud` do ID Token validados. `10.5.1` `10.5.4` · L2
- [ ] Resource server aceita só tokens emitidos para ele. `10.3.1` · L2

## V11 Criptografia

- [ ] Sem modos inseguros (ECB) nem padding fraco (PKCS#1 v1.5); só cifras aprovadas como AES-GCM. `11.3.1` `11.3.2` · L1
- [ ] Só funções de hash aprovadas. `11.4.1` · L1
- [ ] Senhas com função de derivação lenta (Argon2id, scrypt, bcrypt, PBKDF2). `11.4.2` · L2
- [ ] Números aleatórios não adivinháveis com CSPRNG. `11.5.1` · L2
- [ ] Bibliotecas validadas, agilidade criptográfica, inventário e política de chaves. `11.1.1` `11.1.2` `11.2.1` `11.2.2` · L2

## V12 Comunicação segura

- [ ] Só TLS 1.2 e 1.3; TLS em toda conexão externa, com certificados públicos válidos. `12.1.1` `12.2.1` `12.2.2` · L1
- [ ] TLS também nas conexões internas, com certificados validados (nada de `verify=False`). `12.3.1` `12.3.2` `12.3.3` · L2

## V13 Configuração

- [ ] Sem `.git`/`.svn` expostos no deploy. `13.4.1` · L1
- [ ] Debug desligado, sem listagem de diretórios, sem `TRACE`, docs internas não expostas. `13.4.2` `13.4.3` `13.4.4` `13.4.5` · L2
- [ ] Segredos em gerenciador, com menor privilégio. `13.3.1` `13.3.2` · L2
- [ ] Allowlist de destinos de saída do servidor. `13.2.4` `13.2.5` · L2

## V14 Proteção de dados

- [ ] Nada sensível em URL ou query string. `14.2.1` · L1
- [ ] Dados autenticados limpos do navegador ao sair (`Clear-Site-Data`). `14.3.1` · L1
- [ ] Dados sensíveis classificados, com requisitos de proteção por nível. `14.1.1` `14.1.2` · L2
- [ ] `Cache-Control: no-store` e nada sensível em `localStorage`. `14.3.2` `14.3.3` · L2

## V15 Código seguro e arquitetura

- [ ] Prazos de correção de dependências vulneráveis definidos e cumpridos. `15.1.1` `15.2.1` · L1
- [ ] Respostas com só os campos necessários. `15.3.1` · L1
- [ ] SBOM mantido. `15.1.2` · L2
- [ ] Proteção contra mass assignment, prototype pollution e parameter pollution. `15.3.3` `15.3.6` `15.3.7` · L2
- [ ] Chamadas externas não seguem redirecionamentos sem necessidade. `15.3.2` · L2

## V16 Logs e tratamento de erros

- [ ] Autenticação, falhas de autorização e eventos de segurança registrados, com metadados. `16.2.1` `16.3.1` `16.3.2` `16.3.3` · L2
- [ ] Logs protegidos contra injeção, acesso indevido e adulteração; enviados a sistema separado. `16.4.1` `16.4.2` `16.4.3` · L2
- [ ] Mensagem genérica em erros; falha segura (sem fail open); handler de último recurso. `16.5.1` `16.5.3` `16.5.4` · L2

> V17 (WebRTC) não está resumido aqui. Se usar WebRTC, consulte o capítulo oficial.
