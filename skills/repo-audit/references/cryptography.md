<!-- Cópia gerada de guidelines/cryptography.md por tools/sync_skill_references.py. Não edite aqui. -->

# Criptografia

> Última revisão: 2026-12

Referências: [OWASP Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html), [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [Mozilla Server Side TLS](https://wiki.mozilla.org/Security/Server_Side_TLS), [NIST SP 800-131A](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final).

**Regra nº 1:** não implemente primitivas criptográficas. Use bibliotecas de alto nível (libsodium/PyNaCl, `cryptography` do Python, Web Crypto, Tink) e o KMS da sua nuvem.

## Aprovados e proibidos

| Uso | ✅ Use | ❌ Nunca |
|---|---|---|
| Hash de senha | **Argon2id**, scrypt, bcrypt (custo ≥ 10; atenção ao limite de 72 bytes) | MD5, SHA-1, SHA-256 puro, sem salt |
| Criptografia simétrica | **AES-256-GCM**, ChaCha20-Poly1305, XChaCha20-Poly1305 | DES, 3DES, RC4, AES-ECB, CBC sem MAC |
| Hash de integridade | SHA-256, SHA-384, SHA-512, SHA-3, BLAKE2/3 | MD5, SHA-1 |
| MAC | HMAC-SHA256 | Hash concatenado `sha256(key + msg)` |
| Assinatura | Ed25519, ECDSA P-256, RSA-PSS ≥ 3072 | RSA < 2048, PKCS#1 v1.5 em designs novos |
| Troca de chaves | X25519, ECDH P-256 | DH < 2048 |
| Aleatoriedade | `crypto.randomBytes`, `crypto.getRandomValues`, `secrets` (Python) | `Math.random()`, `random` (Python) |
| Transporte | TLS 1.3 (TLS 1.2 com suítes AEAD) | SSL, TLS 1.0, TLS 1.1 |
| JWT | EdDSA, ES256, RS256; HS256 só com segredo forte | `alg: none`, algoritmo escolhido pelo token |

## Faça

- **Nonce/IV únicos** por mensagem em GCM. Nunca reutilize com a mesma chave.
- **Envelope encryption:** chave de dados por registro, protegida por uma chave mestra no KMS.
- **Rotação de chaves** com versionamento (guarde o `key_id` junto do texto cifrado).
- **Comparação em tempo constante** para tokens e MACs (`crypto.timingSafeEqual`, `hmac.compare_digest`).
- **Planejamento pós-quântico:** acompanhe ML-KEM (FIPS 203) e ML-DSA (FIPS 204). Para dados de longa vida, prefira TLS com troca de chaves híbrida quando disponível.

## Exemplo: AES-GCM (Python)

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

key = AESGCM.generate_key(bit_length=256)   # na prática, vem do KMS
aes = AESGCM(key)
nonce = os.urandom(12)                       # único por mensagem
ct = aes.encrypt(nonce, plaintext, associated_data)
pt = aes.decrypt(nonce, ct, associated_data)
```

## Exemplo: token aleatório (Node)

```ts
import { randomBytes, createHash } from "node:crypto";
const token = randomBytes(32).toString("base64url");           // envie ao usuário
const stored = createHash("sha256").update(token).digest("hex"); // guarde só o hash
```

## Exemplo: token aleatório (Go)

```go
import "crypto/rand"

token := rand.Text() // Go 1.24+: 26 caracteres base32, 128 bits do CSPRNG
// Versões anteriores: b := make([]byte, 32); _, _ = rand.Read(b); base64.RawURLEncoding.EncodeToString(b)
```

## Exemplo: AES-GCM e token aleatório (Java)

```java
SecureRandom rng = new SecureRandom();

byte[] nonce = new byte[12];                       // único por mensagem
rng.nextBytes(nonce);
Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
c.init(Cipher.ENCRYPT_MODE, key, new GCMParameterSpec(128, nonce)); // key: SecretKey de 256 bits, do KMS
c.updateAAD(associatedData);
byte[] ct = c.doFinal(plaintext);

byte[] t = new byte[32];
rng.nextBytes(t);
String token = Base64.getUrlEncoder().withoutPadding().encodeToString(t);
```
