<!-- Cópia gerada de templates/threat-model.md por tools/sync_skill_references.py. Não edite aqui. -->

# Threat model: <nome da feature/sistema>

> Última revisão: 2026-12
>
> Baseado no [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) e no [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/). Responde a quatro perguntas: **O que estamos construindo? O que pode dar errado? O que vamos fazer a respeito? Fizemos um bom trabalho?**

| Campo | Valor |
|---|---|
| Autor(es) | |
| Data | |
| Revisores | |
| Status | Rascunho / Revisado / Aprovado |
| Links | PR, spec, ticket |

## 1. O que estamos construindo?

**Descrição curta:**

**Ativos** (o que precisa de proteção): dados de usuário, credenciais, dinheiro, disponibilidade...

**Atores:** usuário anônimo, usuário autenticado, admin, serviço externo, atacante...

**Diagrama de fluxo de dados** (Mermaid funciona no GitHub):

```mermaid
flowchart LR
  U[Usuário] -->|HTTPS| FE[Front-end]
  FE -->|API + cookie de sessão| API[API]
  API -->|SQL/TLS| DB[(Banco)]
  API -->|HTTPS| EXT[Serviço externo]
  subgraph Fronteira de confiança: rede interna
    API
    DB
  end
```

**Fronteiras de confiança:** onde os dados cruzam de um nível de confiança para outro.

## 2. O que pode dar errado? (STRIDE)

| # | Categoria | Ameaça | Componente | Probabilidade | Impacto |
|---|---|---|---|---|---|
| T1 | **S**poofing (falsificação de identidade) | | | Baixa/Média/Alta | Baixo/Médio/Alto |
| T2 | **T**ampering (adulteração) | | | | |
| T3 | **R**epudiation (repúdio) | | | | |
| T4 | **I**nformation disclosure (vazamento) | | | | |
| T5 | **D**enial of service | | | | |
| T6 | **E**levation of privilege | | | | |

Perguntas úteis:

- Como alguém acessaria dados de outro usuário/tenant?
- O que acontece se esta entrada for maliciosa, enorme ou malformada?
- E se o serviço externo for comprometido ou ficar fora do ar?
- Como essa feature pode ser abusada em escala (bots, fraude)?
- Se for um fluxo com LLM: e se o conteúdo processado tiver instruções maliciosas?

## 3. O que vamos fazer a respeito?

| Ameaça | Mitigação | Decisão | Responsável | Ticket |
|---|---|---|---|---|
| T1 | | Mitigar / Aceitar / Transferir / Evitar | | |

Riscos **aceitos** precisam de justificativa e de quem aceitou.

## 4. Fizemos um bom trabalho?

- [ ] Todas as fronteiras de confiança foram analisadas.
- [ ] Cada ameaça de impacto alto tem mitigação ou aceite formal.
- [ ] Mitigações viraram tickets e/ou testes.
- [ ] Data de revisão definida (ou: revisar quando o design mudar).
