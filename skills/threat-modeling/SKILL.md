---
name: threat-modeling
description: Conduz um threat model (STRIDE) de uma feature, arquitetura ou integração e produz o documento preenchido com ameaças priorizadas e mitigações. Use ao planejar features novas, mudanças de arquitetura ou quando pedirem "threat model" ou "análise de riscos".
---

# Threat modeling

Produza um threat model usando o template `templates/threat-model.md` deste repositório.

## Passos

1. **Entenda o sistema.** Leia a spec, o código e os diagramas disponíveis. Se faltar informação essencial (quem usa, quais dados, quais integrações), pergunte. Não invente.
2. **Liste ativos e atores.** O que vale a pena proteger e quem interage com o sistema, incluindo atacantes (anônimo, usuário malicioso, insider, serviço comprometido).
3. **Desenhe o fluxo de dados** em Mermaid, marcando as **fronteiras de confiança** (navegador ↔ API, API ↔ terceiros, tenant ↔ tenant, usuário ↔ LLM).
4. **Aplique STRIDE em cada fronteira:**
   - **S**poofing: alguém pode se passar por outro usuário ou serviço?
   - **T**ampering: dados podem ser alterados em trânsito, em repouso ou no cliente?
   - **R**epudiation: ações importantes ficam registradas de forma confiável?
   - **I**nformation disclosure: dados podem vazar (IDOR, logs, erros, cache, contexto de LLM)?
   - **D**enial of service: há recursos caros sem limite?
   - **E**levation of privilege: um usuário comum pode virar admin ou acessar outro tenant?
   Se houver LLM, inclua prompt injection, excessive agency e vazamento de contexto (`standards/owasp-llm-top10.md`).
5. **Priorize** por probabilidade × impacto. Seja concreto: "usuário autenticado troca `orgId` no body de `POST /invites` e convida pessoas para outra organização" é melhor que "falha de autorização".
6. **Proponha mitigações** específicas e testáveis, com referência ao guia relevante em `guidelines/`. Indique o que deve virar teste automatizado.
7. **Liste riscos residuais** e o que precisa de decisão humana (aceitar, transferir).

## Saída

O documento completo no formato do template, pronto para salvar em `docs/security/threat-model-<feature>.md` no projeto. Termine com as 3 ações mais importantes.
