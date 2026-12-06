// next.config.mjs: headers de segurança estáticos.
//
// CSP: fica em next-proxy.mjs (salve como proxy.js), com nonce por requisição.
// Uma CSP estática com "script-src 'self'" quebra o App Router em produção, porque o
// Next.js injeta scripts inline para hidratar a página.
// Se as páginas precisam continuar estáticas (sem nonce), as opções são:
//   - "script-src 'self' 'unsafe-inline'": funciona, mas a CSP deixa de barrar XSS com script inline;
//   - SRI experimental (experimental.sri) com "script-src 'self'": hashes gerados no build.
// Ref.: https://nextjs.org/docs/app/guides/content-security-policy

const securityHeaders = [
  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
  { key: "Cross-Origin-Opener-Policy", value: "same-origin" },
  { key: "X-Frame-Options", value: "DENY" },
];

/** @type {import('next').NextConfig} */
const nextConfig = {
  poweredByHeader: false,
  async headers() {
    return [{ source: "/:path*", headers: securityHeaders }];
  },
};

export default nextConfig;
