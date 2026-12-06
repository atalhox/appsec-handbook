# Docker

> Última revisão: 2026-12

Referências: [OWASP Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), [CIS Docker Benchmark](https://www.cisecurity.org/benchmark/docker).

## Checklist

- [ ] Imagem base mínima (`-slim`, distroless ou Alpine) e fixada por versão/digest.
- [ ] Multi-stage build: o compilador e as dependências de dev não chegam à imagem final.
- [ ] `USER` não-root (UID fixo, ≥ 10000 ajuda em Kubernetes).
- [ ] Sem segredos em `ENV`, `ARG` ou camadas. Use `RUN --mount=type=secret`.
- [ ] `.dockerignore` excluindo `.git`, `.env` e chaves.
- [ ] Scan da imagem no CI (Trivy) bloqueando CVEs críticos.
- [ ] Em execução: `--read-only`, `--cap-drop=ALL`, `--security-opt=no-new-privileges`, limites de CPU e memória.
- [ ] Nunca montar `/var/run/docker.sock` em containers de aplicação.

```bash
docker run --read-only --tmpfs /tmp --cap-drop=ALL \
  --security-opt=no-new-privileges --memory=512m --cpus=1 \
  -p 3000:3000 minha-app:1.2.3
```

Arquivos: [Dockerfile.node](Dockerfile.node) · [Dockerfile.python](Dockerfile.python) · [.dockerignore](.dockerignore)
