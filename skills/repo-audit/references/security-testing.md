<!-- Cópia gerada de guidelines/security-testing.md por tools/sync_skill_references.py. Não edite aqui. -->

# Testes de segurança

> Última revisão: 2026-12

Referências: [OWASP Web Security Testing Guide (WSTG), versão estável](https://owasp.org/www-project-web-security-testing-guide/stable/), [OWASP ASVS 5.0](https://owasp.org/www-project-application-security-verification-standard/), [ZAP](https://www.zaproxy.org/docs/), [NIST SSDF (SP 800-218) PW.7 e PW.8](https://csrc.nist.gov/projects/ssdf).

Nenhuma ferramenta cobre tudo. Scanners acham injeção e configuração; **falhas de autorização e de lógica de negócio só aparecem com testes escritos por quem conhece o sistema**.

## Camadas

| Camada | O que acha | Ferramentas | Quando |
|---|---|---|---|
| **Testes de autorização** (unitários/integração) | IDOR/BOLA, escalada de privilégio, isolamento de tenant | O framework de testes do projeto | Todo PR |
| **SAST** | Injeção, uso perigoso de APIs, segredos | Semgrep, CodeQL | Todo PR ([security.yml](https://github.com/atalhox/appsec-handbook/blob/main/configs/ci/security.yml)) |
| **SCA** | Dependências vulneráveis | Dependabot, `osv-scanner`, Trivy | Todo PR + agendado |
| **Secret scan** | Credenciais no código e no histórico | gitleaks, push protection | Pre-commit + todo PR |
| **IaC / container** | Misconfiguração, imagens com CVE | Trivy, Checkov, hadolint | Todo PR |
| **DAST** | Headers, XSS refletido, injeção em runtime, configuração do servidor | ZAP (baseline/API scan) | Em staging, a cada deploy ou noturno |
| **Fuzzing** | Crashes e erros de parsing com entradas inesperadas | Schemathesis (APIs), fuzzing nativo do Go (`go test -fuzz`), Atheris, Jazzer | Parsers, protocolos, APIs públicas |
| **Revisão manual / pentest** | Lógica de negócio, cadeias de vulnerabilidades | Pessoas (WSTG como roteiro) | Releases significativos, ASVS L2+ |

## Faça

- **Teste de acesso negado para cada endpoint** que lida com objetos: usuário B tenta ler, alterar e apagar o recurso do usuário A e recebe 403/404. Um teste para usuário anônimo. Um teste para outro tenant.
- **Casos de abuso como critérios de aceite** ([`templates/security-spec.md`](https://github.com/atalhox/appsec-handbook/blob/main/templates/security-spec.md)), transformados em testes automatizados.
- **Testes de regressão** para toda vulnerabilidade corrigida: o teste reproduz o ataque e passa a falhar se a correção for removida.
- **DAST autenticado:** dê ao ZAP uma sessão de usuário de teste, senão ele só testa a página de login. Rode contra staging, nunca contra produção sem combinar.
- **Fuzzing guiado pelo schema** em APIs com OpenAPI/GraphQL (Schemathesis): acha 500s, que são sinais de validação ausente ([error-handling.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/error-handling.md)).
- **Triagem de achados** com prazo pela severidade ([vulnerability-management.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/vulnerability-management.md)). Falsos positivos são suprimidos **no código**, com justificativa (`# nosemgrep: regra -- motivo`).
- **Meça cobertura de controles**, não só de linhas: quantos endpoints têm teste de autorização?

## Nunca faça

- Rodar scanner ativo (DAST, fuzzing) contra produção ou sistemas de terceiros sem autorização por escrito.
- Desligar uma regra do SAST no projeto inteiro por causa de um falso positivo.
- Usar dados reais de clientes em ambientes de teste ([data-privacy.md](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/data-privacy.md)).
- Tratar "o scanner não achou nada" como prova de segurança.

## Exemplo: teste de autorização (pytest + FastAPI)

```python
import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize("method", ["get", "patch", "delete"])
def test_user_b_cannot_access_user_a_document(client: TestClient, user_a, user_b, method):
    doc = create_document(owner=user_a)
    resp = getattr(client, method)(f"/documents/{doc.id}", headers=auth_headers(user_b))
    assert resp.status_code == 404  # 404 para não revelar que o recurso existe


def test_anonymous_is_rejected(client: TestClient, user_a):
    doc = create_document(owner=user_a)
    assert client.get(f"/documents/{doc.id}").status_code == 401
```

## Exemplo: ZAP baseline no CI (GitHub Actions)

```yaml
dast:
  runs-on: ubuntu-latest
  permissions:
    contents: read
  steps:
    - name: ZAP baseline (passivo) contra staging
      run: |
        docker run --rm -v "$PWD:/zap/wrk:rw" ghcr.io/zaproxy/zaproxy:stable \
          zap-baseline.py -t "$STAGING_URL" -r zap-report.html -I
      env:
        STAGING_URL: ${{ vars.STAGING_URL }}
```

> Em produção do seu CI, fixe a imagem do ZAP por digest. O `-I` não falha o build em avisos; tire-o quando a linha de base estiver limpa.

## Exemplo: fuzzing de API com Schemathesis

```bash
uvx schemathesis run https://staging.example.com/openapi.json \
  --header "Authorization: Bearer $TEST_TOKEN" \
  --checks all --max-examples 200
```
