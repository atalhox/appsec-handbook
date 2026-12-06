"""FastAPI: headers de segurança, CORS restrito e hosts confiáveis.

Rode o Uvicorn com --no-server-header: o header `server: uvicorn` é escrito pelo
servidor depois do middleware, então não dá para removê-lo aqui.
"""
import os

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

# Falhe fechado: a documentação interativa só liga quando o ambiente diz
# explicitamente que é desenvolvimento. Variável ausente = produção.
is_dev = os.getenv("ENV") == "development"
app = FastAPI(
    docs_url="/docs" if is_dev else None,
    redoc_url=None,
    openapi_url="/openapi.json" if is_dev else None,
)

app.add_middleware(TrustedHostMiddleware, allowed_hosts=os.getenv("ALLOWED_HOSTS", "localhost").split(","))
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o for o in os.getenv("CORS_ORIGINS", "").split(",") if o],  # nunca "*" com credentials
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

SECURITY_HEADERS = {
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'",  # API pura
    "Strict-Transport-Security": "max-age=63072000; includeSubDomains",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
    "Cross-Origin-Opener-Policy": "same-origin",
    "Cache-Control": "no-store",
}


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    for k, v in SECURITY_HEADERS.items():
        response.headers.setdefault(k, v)
    return response


# Rode atrás de um proxy com TLS. Ex.:
#   uvicorn app:app --no-server-header --proxy-headers --forwarded-allow-ips="<ip do proxy>"
