<!-- Cópia gerada de guidelines/logging-monitoring.md por tools/sync_skill_references.py. Não edite aqui. -->

# Logs e monitoramento

> Última revisão: 2026-12

Referências: [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [OWASP Logging Vocabulary](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html).

## Registre (eventos de segurança)

- Login com sucesso e com falha, logout, MFA, reset de senha.
- Falhas de autorização (403) e de validação em volume.
- Mudanças de permissão, papel, e-mail, senha e chaves de API.
- Ações administrativas e acesso a dados sensíveis (trilha de auditoria).
- Erros de aplicação (500), rate limits atingidos, tokens inválidos.

Cada evento deve ter: timestamp UTC, ID do evento, ID do usuário/serviço, IP, user agent, request/trace ID, recurso, ação e resultado.

## Nunca registre

Senhas, tokens, cookies, headers `Authorization`, chaves de API, números de cartão, CVV, CPF/RG completos, dados de saúde ou corpos de requisição inteiros sem filtro.

## Faça

- **Logs estruturados (JSON)** com redação automática de campos sensíveis.
- **Neutralize a entrada** no log (quebras de linha, caracteres de controle) para evitar log injection.
- **Centralize** fora do host da aplicação (Datadog, Grafana Loki, Elastic, CloudWatch, Sentry) com acesso restrito.
- **Alertas acionáveis**, por exemplo:
  - Pico de falhas de login (credential stuffing).
  - Muitos 403 de um mesmo usuário (enumeração / IDOR).
  - Login de admin a partir de local ou dispositivo novo.
  - Criação de chave de API ou mudança de permissão fora do horário.
- **Retenção** definida (por exemplo, 90 dias quentes, 1 ano arquivado) e alinhada à LGPD.
- **Integridade:** os logs de auditoria não podem ser apagados pela aplicação.

## Exemplo: redação com pino (Node)

```ts
import pino from "pino";
export const logger = pino({
  redact: {
    paths: ["req.headers.authorization", "req.headers.cookie", "*.password", "*.token", "*.cpf"],
    censor: "[REDACTED]",
  },
});

logger.info({ event: "auth.login.fail", userId, ip: req.ip, reason: "bad_password" });
```

## Exemplo: structlog (Python)

```python
import structlog
SENSITIVE = {"password", "token", "authorization", "cpf"}

def redact(_, __, event_dict):
    for k in list(event_dict):
        if k.lower() in SENSITIVE:
            event_dict[k] = "[REDACTED]"
    return event_dict

structlog.configure(processors=[redact, structlog.processors.JSONRenderer()])
```
