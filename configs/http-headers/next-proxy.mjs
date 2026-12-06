// proxy.js do Next.js 16+ (antes, middleware.js): CSP com nonce por requisição.
// Salve na raiz do projeto (ou em src/) como proxy.js, ou como proxy.ts.
// Ref.: https://nextjs.org/docs/app/guides/content-security-policy
//
// Por que um proxy: o App Router injeta scripts inline para hidratar a página. Com
// "script-src 'self'" sem nonce, o site quebra em produção. O Next.js lê o nonce do header
// Content-Security-Policy da requisição e o aplica sozinho aos scripts dele e aos <Script>.
//
// Requisitos e custos:
// - Toda página que recebe a CSP é renderizada sob demanda (sem estático/ISR, sem PPR).
//   Se uma página não ler headers()/cookies(), force com `await connection()` (next/server).
// - Scripts de terceiros: passe o nonce lendo `(await headers()).get("x-nonce")`.
// - Comece com Content-Security-Policy-Report-Only e troque depois de validar.
// Os demais headers (HSTS, nosniff...) continuam em next.config.mjs.
import { NextResponse } from "next/server";

export function proxy(request) {
  const nonce = Buffer.from(crypto.randomUUID()).toString("base64");
  const isDev = process.env.NODE_ENV === "development";

  const csp = [
    "default-src 'self'",
    // 'unsafe-eval' só em desenvolvimento: o React usa eval para mostrar stacks do servidor
    `script-src 'self' 'nonce-${nonce}' 'strict-dynamic'${isDev ? " 'unsafe-eval'" : ""}`,
    `style-src 'self' ${isDev ? "'unsafe-inline'" : `'nonce-${nonce}'`}`,
    "img-src 'self' blob: data:",
    "font-src 'self'",
    "connect-src 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
    "upgrade-insecure-requests",
  ].join("; ");

  const requestHeaders = new Headers(request.headers);
  requestHeaders.set("x-nonce", nonce);
  requestHeaders.set("Content-Security-Policy", csp);

  const response = NextResponse.next({ request: { headers: requestHeaders } });
  response.headers.set("Content-Security-Policy", csp);
  return response;
}

export const config = {
  matcher: [
    {
      // Páginas; ficam de fora rotas de API e arquivos estáticos, que não executam scripts.
      source: "/((?!api|_next/static|_next/image|favicon.ico).*)",
      missing: [
        { type: "header", key: "next-router-prefetch" },
        { type: "header", key: "purpose", value: "prefetch" },
      ],
    },
  ],
};
