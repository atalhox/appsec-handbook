# Requisitos de segurança: <nome da feature>

> Última revisão: 2026-12
>
> Anexe à spec/PRD da feature. Referências: [OWASP ASVS 5.0](https://owasp.org/www-project-application-security-verification-standard/), [Top 10](../standards/owasp-top10.md).

## Contexto

- **Dados tratados:** (classe: público / interno / pessoal / sensível; ver [data-privacy](../guidelines/data-privacy.md))
- **Quem pode usar:** (anônimo, autenticado, papéis)
- **Nível ASVS alvo:** L1 / L2 / L3
- **Threat model:** link

## Requisitos

### Autenticação e sessão

- [ ] REQ-AUTH-1: ...

### Autorização

- [ ] REQ-AZ-1: Usuário só acessa recursos do próprio tenant/dono. Teste: B não acessa recurso de A (404).
- [ ] REQ-AZ-2: ...

### Entrada e saída

- [ ] REQ-IN-1: Todos os campos validados por schema (tipos, tamanhos, formatos).
- [ ] REQ-IN-2: ...

### Dados e privacidade

- [ ] REQ-DATA-1: Campos sensíveis criptografados em repouso / não registrados em log.
- [ ] REQ-DATA-2: Retenção: ...

### Abuso e disponibilidade

- [ ] REQ-ABUSE-1: Rate limit de X req/min por usuário em ...
- [ ] REQ-ABUSE-2: ...

### Logs e auditoria

- [ ] REQ-LOG-1: Registrar eventos ... com usuário, IP e resultado.

## Casos de abuso (critérios de aceite negativos)

- Como **atacante autenticado**, tento alterar o ID na URL para ver o recurso de outro usuário → recebo 404.
- Como **bot**, envio 1000 requisições por minuto → sou limitado após N.
- ...

## Fora de escopo / riscos aceitos

- ...
