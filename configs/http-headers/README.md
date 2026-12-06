# Headers HTTP de segurança

Referências: [OWASP HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), [MDN CSP](https://developer.mozilla.org/docs/Web/HTTP/CSP). Teste em <https://securityheaders.com> e <https://observatory.mozilla.org>.

| Header | Valor recomendado | Protege contra |
|---|---|---|
| `Content-Security-Policy` | Ver arquivos (comece com `Content-Security-Policy-Report-Only`) | XSS, injeção de conteúdo |
| `Strict-Transport-Security` | `max-age=63072000; includeSubDomains; preload` | Downgrade para HTTP |
| `X-Content-Type-Options` | `nosniff` | MIME sniffing |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | Vazamento de URL |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` | Abuso de APIs do navegador |
| `Cross-Origin-Opener-Policy` | `same-origin` | Ataques cross-window |
| `X-Frame-Options` | `DENY` (legado; prefira `frame-ancestors` na CSP) | Clickjacking |

**Remova:** `Server` com versão, `X-Powered-By`.

**Não use:** `X-XSS-Protection` (obsoleto; use `0` ou omita).

## Implantando uma CSP sem quebrar o site

1. Publique como `Content-Security-Policy-Report-Only` com `report-to`/`report-uri`.
2. Ajuste até não haver violações legítimas.
3. Troque para `Content-Security-Policy`.
4. Prefira nonces ou hashes a `'unsafe-inline'`. Com nonces, `'strict-dynamic'` simplifica o uso de scripts de terceiros.

> **HSTS `preload`:** só adicione depois de confirmar que **todos** os subdomínios funcionam em HTTPS. Remover da lista de preload demora meses.

Arquivos: [nginx.conf](nginx.conf) · [next.config.mjs](next.config.mjs) · [express-helmet.ts](express-helmet.ts) · [fastapi.py](fastapi.py)
