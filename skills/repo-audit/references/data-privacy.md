<!-- Cópia gerada de guidelines/data-privacy.md por tools/sync_skill_references.py. Não edite aqui. -->

# Privacidade e proteção de dados (LGPD)

> Última revisão: 2026-12

Referências: [Lei 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), [ANPD](https://www.gov.br/anpd/), [OWASP User Privacy Protection](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html).

> Este guia é orientação técnica, não aconselhamento jurídico. Valide com o DPO (encarregado) ou com o jurídico.

## Classifique os dados

| Classe | Exemplos | Controles mínimos |
|---|---|---|
| **Público** | Conteúdo do site | Integridade |
| **Interno** | Métricas, documentos internos | Autenticação |
| **Pessoal** | Nome, e-mail, telefone, IP, CPF | Criptografia em trânsito e em repouso, acesso restrito, base legal |
| **Pessoal sensível** (art. 5º, II) | Saúde, biometria, religião, origem racial, opinião política, vida sexual | Tudo acima + minimização forte, criptografia por campo, auditoria de acesso |
| **Segredos / financeiro** | Senhas, cartões, chaves | Hash ou tokenização, nunca em log, PCI DSS para cartão |

## Faça

- **Minimização:** colete só o que tem finalidade definida. Cada campo novo precisa de justificativa e base legal.
- **Privacy by design:** inclua privacidade no threat model ([`templates/threat-model.md`](https://github.com/atalhox/appsec-handbook/blob/main/templates/threat-model.md)).
- **Criptografia** em trânsito (TLS) e em repouso. Use criptografia por campo para dados sensíveis.
- **Pseudonimização** em analytics e ambientes de teste. **Nunca** use dados reais de produção em dev ou staging sem anonimizar.
- **Retenção:** defina prazos e implemente a exclusão automática.
- **Direitos do titular** (art. 18): acesso, correção, portabilidade, exclusão e revogação de consentimento. Tenha um processo, de preferência automatizado.
- **Inventário (ROPA):** quais dados, onde estão, por quê, com quem são compartilhados, por quanto tempo.
- **Terceiros:** contrato e avaliação de qualquer fornecedor que processe dados pessoais, incluindo provedores de IA. Confira retenção e uso para treino.
- **Incidentes:** a LGPD exige comunicar à ANPD e aos titulares incidentes que possam acarretar risco ou dano relevante. Confira na regulamentação da ANPD o prazo vigente. Ver [`templates/incident-response.md`](https://github.com/atalhox/appsec-handbook/blob/main/templates/incident-response.md).

## Nunca faça

- Dados pessoais em URLs, logs, mensagens de erro, analytics de terceiros ou prompts de IA sem necessidade.
- Exportar a base de produção para notebooks ou máquinas pessoais.
- Manter dados "porque podem ser úteis um dia".
