# Headers HTTP de segurança

> Última revisão: 2026-12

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

**nginx:** um `add_header` dentro de um `location` apaga todos os herdados do `server`. Ver o comentário no topo de [nginx.conf](nginx.conf).

> **HSTS `preload`:** só adicione depois de confirmar que **todos** os subdomínios funcionam em HTTPS. Remover da lista de preload demora meses.

**Next.js (App Router):** a CSP fica em [next-proxy.mjs](next-proxy.mjs), salvo como `proxy.js` na raiz do projeto, com nonce por requisição. Uma CSP estática com `script-src 'self'` quebra a hidratação em produção, e trocar por `'unsafe-inline'` tira da CSP a proteção contra XSS. O nonce exige renderização sob demanda: veja os custos no comentário do arquivo.

**Express e webhooks:** `applySecurity(app, { webhookPaths: ["/webhooks/"] })` tira essas rotas da checagem de CSRF por `Origin` e do `express.json`, porque o remetente é um servidor e a rota precisa do corpo bruto para verificar a assinatura HMAC ([api-security](../../guidelines/api-security.md)). Sem isso, o middleware de CSRF devolve 403 aos webhooks.

Arquivos: [nginx.conf](nginx.conf) · [next.config.mjs](next.config.mjs) + [next-proxy.mjs](next-proxy.mjs) · [express-helmet.ts](express-helmet.ts) · [fastapi.py](fastapi.py)
