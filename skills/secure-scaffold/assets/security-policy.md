<!-- Cópia gerada de templates/security-policy.md por tools/sync_skill_references.py. Não edite aqui. -->

<!-- markdownlint-disable MD025 -->
# Política de segurança: modelo para projetos

> Última revisão: 2026-12
>
> Copie para `SECURITY.md` na raiz do seu repositório (ou em `.github/`) e substitua o que está entre `<>`. Referências: [OWASP Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html), [ISO/IEC 29147](https://www.iso.org/standard/72311.html), [RFC 9116 (security.txt)](https://www.rfc-editor.org/rfc/rfc9116), [disclose.io](https://disclose.io/). O porto seguro abaixo é um ponto de partida: **valide com o jurídico** antes de publicar.

---

# Política de segurança de <Nome do produto>

## Como reportar uma vulnerabilidade

Não abra issue pública. Use um destes canais:

- **Reporte privado do GitHub:** aba *Security* → *Report a vulnerability* deste repositório.
- **E-mail:** <security@exemplo.com.br> (chave PGP: <URL ou fingerprint>, opcional)

Inclua, se possível:

- descrição do problema e impacto esperado;
- passos para reproduzir ou prova de conceito;
- versão, ambiente e configuração afetados;
- como você gostaria de ser creditado (ou se prefere anonimato).

## O que você pode esperar

| Etapa | Prazo |
|---|---|
| Confirmação de recebimento | até <2> dias úteis |
| Triagem e avaliação inicial de severidade | até <5> dias úteis |
| Atualizações de andamento | a cada <14> dias, no mínimo |
| Correção | conforme a severidade: crítica até <72 h>, alta até <14> dias, média até <60> dias |

Ao corrigir, publicaremos um aviso de segurança (GitHub Security Advisory, com CVE quando aplicável) e daremos crédito a quem reportou, salvo pedido em contrário.

## Divulgação coordenada

Pedimos que você não divulgue publicamente a vulnerabilidade até que a correção esteja disponível, ou até <90> dias após o reporte, o que vier primeiro. Se precisarmos de mais tempo, explicaremos o motivo e combinaremos uma nova data com você.

## Versões suportadas

| Versão | Recebe correções de segurança |
|---|---|
| <2.x> | ✅ |
| <1.x> | ✅ até <AAAA-MM-DD> |
| < <1.0> | ❌ |

## Escopo

**Dentro do escopo:** <domínios, apps, APIs, pacotes publicados>.

**Fora do escopo:**

- ataques de negação de serviço (DoS/DDoS) e testes de carga;
- engenharia social, phishing e ataques físicos;
- ferramentas automatizadas que geram grande volume de tráfego;
- relatórios sem impacto demonstrável (ex.: headers ausentes sem cenário de exploração, versões de software visíveis);
- vulnerabilidades em serviços de terceiros, que devem ser reportadas ao fornecedor.

## Porto seguro (safe harbor)

Consideramos autorizada a pesquisa de segurança feita de boa-fé e de acordo com esta política. Não tomaremos medidas legais contra quem:

- fizer esforço razoável para não violar privacidade, destruir dados ou interromper serviços;
- acessar apenas o mínimo de dados necessário para demonstrar o problema, sem guardar, copiar ou divulgar dados de terceiros;
- parar e nos avisar imediatamente ao encontrar dados pessoais;
- não explorar a vulnerabilidade além da prova de conceito;
- respeitar a divulgação coordenada acima.

Se alguém de fora entrar com ação contra você por pesquisa feita conforme esta política, deixaremos claro que ela foi autorizada.

## Recompensas

<Não oferecemos recompensa em dinheiro no momento. / Temos um programa de bug bounty em: URL.>

---

## Também publique: `/.well-known/security.txt`

```text
Contact: mailto:security@exemplo.com.br
Contact: https://github.com/<org>/<repo>/security/advisories/new
Expires: 2027-12-31T23:59:59.000Z
Policy: https://github.com/<org>/<repo>/blob/main/SECURITY.md
Preferred-Languages: pt, en
Canonical: https://exemplo.com.br/.well-known/security.txt
```

> O campo `Expires` é obrigatório na RFC 9116 e deve ser renovado antes de vencer (recomenda-se menos de um ano à frente).
