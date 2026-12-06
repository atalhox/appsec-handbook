// Express + helmet + rate limit + CORS restrito + proteção CSRF por Origin.
// npm i helmet express-rate-limit cors
//
// Uso:
//   const app = express();
//   applySecurity(app, { webhookPaths: ["/webhooks/"] });  // 1º: antes de qualquer rota
//   app.use("/api", apiRouter);  // suas rotas
//   app.use(errorHandler);       // por último: o Express só entrega erros a handlers registrados DEPOIS das rotas
import express from "express";
import helmet from "helmet";
import cors from "cors";
import rateLimit from "express-rate-limit";

const allowedOrigins = new Set(
  (process.env.CORS_ORIGINS ?? "").split(",").map((o) => o.trim()).filter(Boolean),
);

export interface SecurityOptions {
  /**
   * Prefixos das rotas que recebem webhooks (ex.: ["/webhooks/"]). Quem chama é um servidor,
   * sem Origin nem cookie, então essas rotas ficam fora da checagem de CSRF e do express.json:
   * a rota precisa do corpo bruto (express.raw) para verificar a assinatura HMAC.
   * Toda rota sob esses prefixos DEVE verificar a assinatura (guidelines/api-security.md).
   * Nunca use um prefixo que também atenda rotas autenticadas por cookie.
   */
  webhookPaths?: string[];
}

export function applySecurity(app: express.Express, options: SecurityOptions = {}): void {
  const webhookPaths = options.webhookPaths ?? [];
  for (const p of webhookPaths) {
    // Falhe fechado: "/webhooks" sem a barra final também casaria com "/webhooksadmin".
    if (!p.startsWith("/") || !p.endsWith("/") || p === "/") throw new Error(`webhookPaths inválido: ${p}`);
  }
  const isWebhook = (req: express.Request): boolean => webhookPaths.some((p) => req.path.startsWith(p));

  app.disable("x-powered-by");
  app.set("trust proxy", 1); // ajuste ao número real de proxies na frente da app

  app.use(
    helmet({
      contentSecurityPolicy: {
        directives: {
          defaultSrc: ["'self'"],
          scriptSrc: ["'self'"],
          objectSrc: ["'none'"],
          baseUri: ["'self'"],
          frameAncestors: ["'none'"],
          upgradeInsecureRequests: [],
        },
      },
      strictTransportSecurity: { maxAge: 63072000, includeSubDomains: true },
      referrerPolicy: { policy: "strict-origin-when-cross-origin" },
    }),
  );

  // CORS: allowlist explícita. Nunca use origin "*" junto com credentials.
  app.use(
    cors({
      origin: (origin, cb) => cb(null, !origin || allowedOrigins.has(origin)),
      credentials: true,
    }),
  );

  // CSRF: CORS não bloqueia o envio de um <form> de outro site com o cookie de sessão.
  // Para quem usa cookie, recuse requisições que mudam estado vindas de outra origem.
  // Navegadores atuais mandam Origin (ou Sec-Fetch-Site) em POST/PUT/PATCH/DELETE.
  // Ref.: https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
  app.use((req, res, next) => {
    if (["GET", "HEAD", "OPTIONS"].includes(req.method)) return next();
    if (isWebhook(req)) return next(); // autenticado pela assinatura HMAC, não por cookie
    const site = req.get("sec-fetch-site");
    if (site === "same-origin" || site === "none") return next();
    const origin = req.get("origin");
    if (origin && allowedOrigins.has(origin)) return next();
    // Sem Origin nem Sec-Fetch-Site: cliente não-navegador. Aceite só se a rota
    // autentica por header (Bearer), nunca só por cookie.
    if (!origin && !site && req.get("authorization")) return next();
    res.status(403).json({ error: "Origem não permitida" });
  });

  const json = express.json({ limit: "100kb" });
  app.use((req, res, next) => (isWebhook(req) ? next() : json(req, res, next)));

  // Rate limit global e um mais restrito para autenticação
  app.use(rateLimit({ windowMs: 60_000, limit: 300, standardHeaders: "draft-7", legacyHeaders: false }));
  app.use("/auth", rateLimit({ windowMs: 15 * 60_000, limit: 10, standardHeaders: "draft-7", legacyHeaders: false }));
}

// Handler de erro: mensagem genérica para o cliente, detalhe só no log.
// Registre DEPOIS de todas as rotas. Ver guidelines/error-handling.md.
export function errorHandler(
  err: Error,
  _req: express.Request,
  res: express.Response,
  next: express.NextFunction,
): void {
  if (res.headersSent) return next(err);
  console.error(err); // troque pelo logger estruturado, com request ID
  res.status(500).json({ error: "Erro interno" });
}
