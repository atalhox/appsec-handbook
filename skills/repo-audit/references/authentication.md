<!-- Cópia gerada de guidelines/authentication.md por tools/sync_skill_references.py. Não edite aqui. -->

# Autenticação

> Última revisão: 2026-12

Referências: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html), [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).

## Faça

- **Use um provedor ou biblioteca consolidada** (OIDC com Keycloak, Auth0, Clerk, Cognito, Auth.js, Better Auth...). Escrever autenticação do zero é a maior fonte de bugs.
- **Passkeys/WebAuthn** como opção principal quando possível. Ofereça MFA (TOTP ou WebAuthn), obrigatório para administradores.
- **Senhas:**
  - Mínimo de 8 caracteres com MFA, 15 sem MFA (NIST SP 800-63B). Aceite até pelo menos 64 caracteres e qualquer caractere Unicode.
  - Não exija regras de composição ("1 maiúscula, 1 símbolo") nem troca periódica sem motivo.
  - Bloqueie senhas vazadas ou comuns (por exemplo, [Have I Been Pwned Pwned Passwords](https://haveibeenpwned.com/API/v3#PwnedPasswords) com k-anonymity).
  - Hash com **Argon2id** (ou scrypt/bcrypt). Ver [cryptography.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/cryptography.md).
- **Rate limit** em login, cadastro, reset de senha e verificação de MFA, por IP e por conta.
- **Mensagens genéricas:** "Usuário ou senha inválidos". O reset responde igual exista ou não a conta.
- **Reset de senha:** token aleatório de uso único, com expiração curta (≤ 1 h), guardado como hash. Invalide as sessões existentes após a troca.
- **Sessões:**
  - Gere um novo ID de sessão após o login (evita session fixation).
  - Expiração por inatividade e absoluta. Invalide no servidor ao fazer logout.
  - Cookie: `HttpOnly; Secure; SameSite=Lax; Path=/`, de preferência com prefixo `__Host-`.
- **CSRF:** `SameSite` + token CSRF (ou verificação de `Origin`) em toda requisição que muda estado e usa cookie.
- **OAuth/OIDC:** Authorization Code + PKCE, `redirect_uri` exato, valide `state`, `nonce`, `iss`, `aud` e `exp`.

## Nunca faça

- Guardar senha em texto puro, criptografada de forma reversível ou com hash rápido (MD5, SHA-*).
- Colocar tokens de sessão ou de acesso em URL.
- Guardar tokens de longa duração em `localStorage` (vulnerável a XSS). Prefira cookie `HttpOnly`.
- Aceitar JWT com `alg: none` ou deixar o token escolher o algoritmo.
- Revelar se um e-mail está cadastrado.

## Exemplo: cookie de sessão (Express)

```ts
app.use(session({
  name: "__Host-sid",
  secret: process.env.SESSION_SECRET!, // vindo do gerenciador de segredos
  resave: false,
  saveUninitialized: false,
  cookie: { httpOnly: true, secure: true, sameSite: "lax", path: "/", maxAge: 1000 * 60 * 60 * 8 },
}));

// Após autenticar com sucesso:
req.session.regenerate((err) => { /* ... depois grava o userId */ });
```

## Exemplo: hash de senha (Python)

```python
from argon2 import PasswordHasher  # pip install argon2-cffi

ph = PasswordHasher()  # parâmetros padrão seguem a RFC 9106
hash_ = ph.hash(password)
ph.verify(hash_, attempt)        # lança exceção se não confere
if ph.check_needs_rehash(hash_):
    hash_ = ph.hash(attempt)     # atualiza parâmetros com o tempo
```

## Exemplo: hash de senha (Go)

```go
import "golang.org/x/crypto/bcrypt"

// bcrypt aceita no máximo 72 bytes: recuse senhas maiores na validação (ou use Argon2id).
hash, err := bcrypt.GenerateFromPassword([]byte(password), 12)
err = bcrypt.CompareHashAndPassword(hash, []byte(attempt)) // nil = confere (tempo constante)
```

## Exemplo: hash de senha (Java, Spring Security)

```java
// Argon2id com os parâmetros recomendados pelo Spring Security 5.8+ (requer BouncyCastle)
PasswordEncoder encoder = Argon2PasswordEncoder.defaultsForSpringSecurity_v5_8();
String hash = encoder.encode(password);
boolean ok = encoder.matches(attempt, hash);
```
