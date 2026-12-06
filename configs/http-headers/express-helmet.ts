// Express + helmet + rate limit + CORS restrito.
// npm i helmet express-rate-limit cors
import express from "express";
import helmet from "helmet";
import cors from "cors";
import rateLimit from "express-rate-limit";

const app = express();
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
const allowedOrigins = (process.env.CORS_ORIGINS ?? "").split(",").filter(Boolean);
app.use(
  cors({
    origin: (origin, cb) => cb(null, !origin || allowedOrigins.includes(origin)),
    credentials: true,
  }),
);

app.use(express.json({ limit: "100kb" }));

// Rate limit global e um mais restrito para autenticação
app.use(rateLimit({ windowMs: 60_000, limit: 300, standardHeaders: "draft-7", legacyHeaders: false }));
app.use("/auth", rateLimit({ windowMs: 15 * 60_000, limit: 10 }));

// Handler de erro: mensagem genérica para o cliente, detalhe só no log
app.use((err: Error, _req: express.Request, res: express.Response, _next: express.NextFunction) => {
  console.error(err); // troque pelo logger estruturado
  res.status(500).json({ error: "Erro interno" });
});

export default app;
