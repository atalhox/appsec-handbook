# Checklist: antes do release / go-live

> Última revisão: 2026-12

## Automatizado (deve estar verde)

- [ ] SAST (CodeQL/Semgrep) sem achados críticos ou altos abertos.
- [ ] SCA sem vulnerabilidades críticas/altas com correção disponível.
- [ ] Scan de imagem (Trivy) sem CVEs críticos.
- [ ] Secret scan limpo no histórico.
- [ ] Testes de autorização passando.

## Configuração de produção

- [ ] Debug desligado, docs de API protegidas ou desligadas se não forem públicas.
- [ ] Headers de segurança validados (securityheaders.com / Mozilla Observatory).
- [ ] TLS válido; HTTP redireciona para HTTPS; HSTS ativo.
- [ ] CORS com allowlist de produção.
- [ ] Segredos de produção distintos dos de staging, no gerenciador, com acesso restrito.
- [ ] Contas e dados de teste removidos; credenciais padrão trocadas.
- [ ] Buckets/storage privados por padrão.

## Operação

- [ ] Logs de segurança chegando ao sistema central, com alertas configurados.
- [ ] Backups funcionando e restauração testada.
- [ ] Runbook de incidente conhecido pelo time ([template](../templates/incident-response.md)).
- [ ] Plano de rollback testado.
- [ ] `security.txt` publicado (para serviços públicos).

## Testes dinâmicos

- [ ] DAST (ZAP baseline, autenticado) em staging sem achados altos ([security-testing](../guidelines/security-testing.md)).
- [ ] Fuzzing da API pública (Schemathesis) sem erros 500.
- [ ] Nenhuma vulnerabilidade com prazo de correção vencido ou exceção expirada ([vulnerability-management](../guidelines/vulnerability-management.md)).

## Para releases significativos

- [ ] Threat model atualizado com as mudanças.
- [ ] Pentest ou revisão de segurança externa (dados sensíveis, pagamentos, nível ASVS L2+).
- [ ] Revisão de privacidade/LGPD para novos tratamentos de dados.
