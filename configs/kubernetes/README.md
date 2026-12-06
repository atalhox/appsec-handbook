# Kubernetes

> Última revisão: 2026-12

Referências: [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/), [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), [OWASP Kubernetes Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Kubernetes_Security_Cheat_Sheet.html), [CIS Kubernetes Benchmark](https://www.cisecurity.org/benchmark/kubernetes).

| Arquivo | O que contém |
|---|---|
| [deployment.yaml](deployment.yaml) | Namespace com Pod Security `restricted`, ServiceAccount sem token, Deployment endurecido e PodDisruptionBudget |
| [networkpolicy.yaml](networkpolicy.yaml) | Deny-by-default e liberações mínimas de entrada (ingress controller) e saída (DNS e banco) |

```bash
kubectl apply -f deployment.yaml      # cria o namespace primeiro
kubectl apply -f networkpolicy.yaml
```

## Faça

- Todo objeto declara `metadata.namespace`. Não dependa de `-n` na linha de comando.
- Pod Security `restricted` em `enforce` no namespace da aplicação.
- Imagem fixada por **digest**, nunca por tag mutável.
- `automountServiceAccountToken: false`, salvo se a app falar com a API do Kubernetes. Nesse caso, Role com verbos e recursos mínimos.
- Segredos sincronizados de um gerenciador (External Secrets Operator, Secrets Store CSI) em vez de `Secret` escrito à mão no repositório.
- NetworkPolicy deny-by-default em ingress **e** egress.
- Valide os manifests no CI (`kubeconform`) e procure misconfigurações (Trivy `misconfig`, Kubescape).

## Nunca faça

- `privileged: true`, `hostNetwork`, `hostPID`, `hostPath` em pods de aplicação.
- Montar `/var/run/docker.sock` ou dar `cluster-admin` a uma ServiceAccount de aplicação.
- Guardar `Secret` em texto (base64 não é criptografia) no Git. Use Sealed Secrets/SOPS se precisar versionar.
