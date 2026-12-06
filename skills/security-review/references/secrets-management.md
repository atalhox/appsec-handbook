<!-- Cópia gerada de guidelines/secrets-management.md por tools/sync_skill_references.py. Não edite aqui. -->

# Gerenciamento de segredos

> Última revisão: 2026-12

Referência: [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).

Segredo é tudo que dá acesso: chaves de API, senhas de banco, tokens, chaves privadas, client secrets OAuth, webhooks assinados e connection strings.

## Faça

- **Guarde em um gerenciador:** AWS Secrets Manager, GCP Secret Manager, Azure Key Vault, HashiCorp Vault, Doppler, 1Password ou Infisical. Ou nas variáveis de ambiente criptografadas da plataforma (Vercel, Fly, Railway, GitHub Actions secrets).
- **Prefira credenciais de curta duração:** OIDC do CI para a nuvem em vez de chaves fixas; IAM roles / Workload Identity em vez de access keys.
- **Um segredo por ambiente e por serviço.** Dev nunca usa segredo de produção.
- **Rotação** periódica e imediata em caso de suspeita. Automatize quando possível.
- **Commite um `.env.example`** com nomes e valores fictícios. O `.env` real vai para o `.gitignore`.
- **Detecção automática:** gitleaks no pre-commit ([`configs/pre-commit/`](https://github.com/atalhox/appsec-handbook/blob/main/configs/pre-commit)) e no CI ([`configs/ci/`](https://github.com/atalhox/appsec-handbook/blob/main/configs/ci)). Ative o *Secret scanning* e o *Push protection* do GitHub.
- **Escopo mínimo:** tokens com só as permissões necessárias e com expiração.

## Nunca faça

- Escrever segredos em código, Dockerfile (`ENV`/`ARG`), `docker-compose.yml` versionado, notebooks, issues, Slack ou prompts de IA.
- Colocar segredos em variáveis com prefixo público (`NEXT_PUBLIC_`, `VITE_`, `REACT_APP_`): elas vão para o bundle do navegador.
- Logar variáveis de ambiente ou objetos de configuração inteiros.
- Embutir chaves privilegiadas em apps mobile ou front-end. Tudo no cliente é público.

## Vazou um segredo? Siga esta ordem

1. **Revogue/rotacione imediatamente** no provedor. Apagar o commit **não** resolve: o histórico, forks e caches já têm o segredo.
2. Verifique os logs de uso do segredo desde o vazamento.
3. Remova do histórico se necessário (`git filter-repo`) e invalide caches.
4. Registre o incidente: [`templates/incident-response.md`](https://github.com/atalhox/appsec-handbook/blob/main/templates/incident-response.md).

## Exemplo: Docker build sem vazar segredo

```dockerfile
# syntax=docker/dockerfile:1
RUN --mount=type=secret,id=npm_token \
    NPM_TOKEN=$(cat /run/secrets/npm_token) npm ci
```

```bash
docker build --secret id=npm_token,env=NPM_TOKEN .
```
