<!-- Cópia gerada de guidelines/error-handling.md por tools/sync_skill_references.py. Não edite aqui. -->

# Tratamento de erros e condições excepcionais

> Última revisão: 2026-12

Referências: [OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions](https://owasp.org/Top10/), [OWASP Error Handling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html), [OWASP ASVS 5.0 V16.5](https://owasp.org/www-project-application-security-verification-standard/) (requisitos 16.5.1 a 16.5.4), [RFC 9457 (Problem Details)](https://www.rfc-editor.org/rfc/rfc9457).

Erros mal tratados causam dois tipos de falha: **vazam informação** (stack trace, SQL, caminhos, versões) e **deixam o sistema aberto** (uma exceção pula a checagem de autorização, uma transação fica pela metade).

## Faça

- **Falhe fechado.** Se a checagem de autorização, a validação de token ou o serviço de políticas der erro, a resposta é negar. Escreva o código para que o caminho padrão seja o de negação.
- **Mensagem genérica para o cliente, detalhe no log.** Devolva um ID de correlação (request ID) que o suporte usa para achar o erro completo no log.
- **Um handler de último recurso** registrado no lugar certo (no Express, depois das rotas), que captura qualquer exceção não tratada, registra e devolve 500 genérico (ASVS 16.5.4).
- **Formato padronizado** de erro em APIs, como Problem Details (RFC 9457): `type`, `title`, `status`, `instance`. Sem campos internos.
- **Transações atômicas:** operações de negócio com várias escritas usam transação; em erro, rollback completo (ASVS 2.3.3).
- **Dependências externas falham:** timeout em toda chamada de rede, retry com backoff e limite, circuit breaker. Decida e documente o comportamento degradado (ASVS 16.5.2).
- **Valide respostas de terceiros** como entrada não confiável: resposta malformada, vazia ou enorme é um caso de erro, não uma exceção inesperada.
- **Limites de recursos:** tamanho de payload, profundidade de JSON, número de itens, tempo de processamento. Estourar o limite gera erro controlado, não crash.
- **Teste os caminhos de erro:** timeout, banco fora, resposta malformada, disco cheio, token expirado no meio do fluxo.
- **Configure o modo produção** do framework: `NODE_ENV=production`, `DEBUG=False` (Django), `app.debug = False` (Flask), `spring.web.error.include-stacktrace=never` e equivalentes.

## Nunca faça

- `catch` vazio, ou `catch` que registra e continua como se nada tivesse acontecido em código de segurança.
- `try { checkPermission() } catch { /* ignora */ }`: o erro vira permissão concedida.
- Retornar `err.message`, `err.stack`, SQL ou caminhos de arquivo na resposta.
- Mensagens que diferenciam casos sensíveis ("usuário não existe" vs. "senha errada"; 403 vs. 404 para objetos de outros usuários).
- Deixar uma exceção derrubar o processo inteiro por causa de uma única requisição malformada.

## Exemplo: fail-open vs. fail-closed (TypeScript)

```ts
// ❌ Se o serviço de políticas cair, todo mundo passa
async function canAccess(user: User, doc: Doc): Promise<boolean> {
  try {
    return await policyService.check(user.id, "read", doc.id);
  } catch {
    return true;
  }
}

// ✅ Erro = negar, com registro para investigação
async function canAccess(user: User, doc: Doc): Promise<boolean> {
  try {
    return (await policyService.check(user.id, "read", doc.id)) === true; // só `true` explícito libera
  } catch (err) {
    logger.error({ event: "authz.check.error", userId: user.id, docId: doc.id, err });
    return false;
  }
}
```

## Exemplo: handler de último recurso com Problem Details (FastAPI)

```python
import logging
import uuid

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

log = logging.getLogger("app")
app = FastAPI()


@app.exception_handler(Exception)
async def unhandled(request: Request, exc: Exception) -> JSONResponse:
    error_id = str(uuid.uuid4())
    log.exception("erro não tratado", extra={"error_id": error_id, "path": request.url.path})
    return JSONResponse(
        status_code=500,
        media_type="application/problem+json",
        content={"type": "about:blank", "title": "Erro interno", "status": 500, "instance": f"urn:uuid:{error_id}"},
    )
```

## Exemplo: Go

```go
// Recupera de panic por requisição, registra e devolve 500 genérico.
func recoverer(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		defer func() {
			if rec := recover(); rec != nil {
				slog.Error("panic", "path", r.URL.Path, "err", rec, "stack", string(debug.Stack()))
				http.Error(w, "Erro interno", http.StatusInternalServerError)
			}
		}()
		next.ServeHTTP(w, r)
	})
}
```
