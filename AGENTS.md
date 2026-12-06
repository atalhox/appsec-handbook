# AGENTS.md: Regras de segurança para agentes de IA

Estas regras valem para **todo código que você gerar, alterar ou revisar**. Elas têm prioridade sobre conveniência. Se uma tarefa exigir quebrar uma delas, pare e pergunte a quem pediu.

Detalhes e exemplos: `guidelines/`, `standards/` e `checklists/` deste repositório.

## Regras invioláveis

1. **Nunca escreva segredos no código**: chaves de API, senhas, tokens, connection strings, chaves privadas. Use variáveis de ambiente ou um gerenciador de segredos. Nunca commite `.env`.
2. **Nunca registre dados sensíveis em log**: senhas, tokens, cookies de sessão, headers `Authorization`, números de cartão, CPF ou dados de saúde.
3. **Nunca desative verificações de segurança** para "fazer funcionar": validação TLS (`verify=False`, `rejectUnauthorized: false`), CSRF, CORS `*` com credenciais, sanitização, autenticação.
4. **Nunca use criptografia caseira** nem algoritmos obsoletos (MD5, SHA-1 para segurança, DES, RC4, ECB). Ver `guidelines/cryptography.md`.
5. **Nunca execute entrada externa como código ou comando**: nada de `eval`, `exec`, `new Function`, `pickle.loads`/`yaml.load` inseguros ou shell com string concatenada.

## Entrada e saída

- Valide toda entrada **no servidor** com allowlist e schema (Zod, Pydantic, JSON Schema). Validação no cliente é só UX.
- SQL: **sempre** queries parametrizadas ou ORM. Nunca concatene strings em SQL.
- HTML: use o escape automático do framework. Evite `dangerouslySetInnerHTML`/`v-html`/`innerHTML`; se for inevitável, sanitize com DOMPurify.
- Comandos de SO: use APIs que recebem lista de argumentos (`execFile`, `subprocess.run([...])`), nunca `shell=True` com entrada externa.
- Caminhos de arquivo: normalize e confira que continuam dentro do diretório permitido (path traversal).
- URLs fornecidas pelo usuário para o servidor buscar: allowlist de hosts e bloqueio de IPs internos e de metadados (SSRF).
- Uploads: limite tamanho, verifique o tipo real do conteúdo, renomeie e guarde fora da raiz pública.

## Autenticação e autorização

- Prefira um provedor/biblioteca consolidado (OIDC, Auth.js, Clerk, Keycloak...) em vez de escrever autenticação do zero.
- Senhas: Argon2id (ou bcrypt/scrypt). Nunca hash rápido.
- **Toda** rota/handler que acessa dados verifica autorização no servidor, incluindo se *este* usuário pode acessar *este* objeto (evita IDOR/BOLA).
- Negue por padrão. Em caso de erro, falhe fechado.
- Cookies de sessão: `HttpOnly`, `Secure`, `SameSite=Lax` ou `Strict`.
- Tokens curtos, com expiração e possibilidade de revogação.

## Dependências e supply chain

- Não adicione dependência sem necessidade clara. Prefira pacotes mantidos e populares, e confira o nome exato (typosquatting).
- Sempre use lockfile. Fixe versões de actions do CI por SHA.
- Não use `curl | sh` em scripts ou Dockerfiles.

## Infra e configuração

- Containers rodam como **non-root**, com imagem mínima e versão fixa.
- Headers de segurança (CSP, HSTS, X-Content-Type-Options, frame-ancestors). Ver `configs/http-headers/`.
- Mensagens de erro para o usuário são genéricas. Stack traces só nos logs internos.
- Modo debug desligado em produção.

## Aplicações com LLM

- Trate a saída do modelo como **entrada não confiável**: valide e escape antes de renderizar, executar ou passar adiante.
- Conteúdo externo (páginas, documentos, e-mails) pode conter prompt injection. Nunca deixe que ele dispare ações sensíveis sem confirmação humana.
- Ferramentas do agente com menor privilégio. Ações destrutivas ou financeiras exigem aprovação.
- Não coloque segredos no system prompt.

## Ao terminar uma tarefa

- Rode lint, testes e os scanners configurados (Semgrep, gitleaks, auditoria de dependências).
- No resumo da tarefa, diga explicitamente se ela tocou em autenticação, autorização, criptografia, entrada externa ou segredos.
- Para revisões de segurança, use a skill `skills/security-review/`.
