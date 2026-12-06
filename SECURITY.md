# Política de segurança

> Última revisão: 2026-12

## Reportando um problema

Encontrou algo neste repositório que pode causar dano se for seguido, como uma configuração insegura, uma recomendação desatualizada ou um segredo exposto por engano?

- **Segredo exposto ou problema sensível:** use o [reporte privado de vulnerabilidades do GitHub](https://github.com/atalhox/appsec-handbook/security/advisories/new) (aba *Security* → *Report a vulnerability*). Não abra issue pública.
- **Recomendação desatualizada ou incorreta:** abra uma issue ([modelo](https://github.com/atalhox/appsec-handbook/issues/new/choose)) ou um PR normalmente.

## Prazos

| Etapa | Prazo |
|---|---|
| Confirmação de recebimento | até 5 dias úteis |
| Avaliação inicial | até 10 dias úteis |
| Correção de configuração de exemplo insegura | até 30 dias |

Avisaremos quando a correção for publicada e, se você quiser, daremos crédito no `CHANGELOG.md` e no aviso de segurança.

## Versões suportadas

Só a versão mais recente da branch `main` (e o release mais recente) recebe correções. Se você copiou arquivos de uma versão antiga, compare com a atual pelo [`CHANGELOG.md`](CHANGELOG.md).

## Porto seguro (safe harbor)

Pesquisa de boa-fé sobre o conteúdo deste repositório é bem-vinda. Não tomaremos medidas contra quem reportar de forma responsável, sem acessar dados de terceiros e dando tempo razoável para a correção antes de divulgar.

## Escopo

Este repositório contém apenas documentação e configurações de exemplo. Vulnerabilidades em produtos de terceiros mencionados aqui devem ser reportadas aos respectivos fornecedores.

## Modelo para os seus projetos

Use o modelo completo em [`templates/security-policy.md`](templates/security-policy.md), que inclui canal de contato, prazos, versões suportadas, porto seguro e divulgação coordenada. Publique também o contato em `/.well-known/security.txt` no seu site ([RFC 9116](https://www.rfc-editor.org/rfc/rfc9116)).
