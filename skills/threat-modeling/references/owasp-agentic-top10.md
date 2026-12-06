<!-- Cópia gerada de standards/owasp-agentic-top10.md por tools/sync_skill_references.py. Não edite aqui. -->

# OWASP Top 10 for Agentic Applications (2026)

> Última revisão: 2026-12

Fonte: <https://genai.owasp.org/top-10-for-agentic-applications-2026/> (publicado em dezembro de 2025 pelo OWASP GenAI Security Project). Complementa o [LLM Top 10](https://github.com/atalhox/appsec-handbook/blob/main/standards/owasp-llm-top10.md): aqui o foco são os riscos de **autonomia**, quando o modelo planeja, chama ferramentas, guarda memória e conversa com outros agentes.

Como fazer, com exemplos: [`guidelines/ai-agents.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/ai-agents.md).

| # | Risco | Como prevenir |
|---|---|---|
| ASI01 | **Agent Goal Hijack** (objetivo sequestrado) | Tratar todo conteúdo lido como não confiável. Separar o modelo que lê do que age (dual LLM). Fixar o objetivo fora do alcance do conteúdo e pedir confirmação humana antes de ações sensíveis. |
| ASI02 | **Tool Misuse and Exploitation** | Ferramentas estreitas, com schema estrito e limites de negócio. Autorização por objeto no servidor da ferramenta. Allowlist de destinos de rede. |
| ASI03 | **Identity and Privilege Abuse** | O agente age com a identidade e o escopo de quem pediu, com tokens curtos. Nada de conta de serviço admin compartilhada. Validar `aud` e não repassar tokens (token passthrough). |
| ASI04 | **Agentic Supply Chain Vulnerabilities** | Servidores MCP, plugins, prompts e modelos de fonte confiável e versão fixada. Revisar descrições de ferramentas a cada atualização (tool poisoning). |
| ASI05 | **Unexpected Code Execution (RCE)** | Código gerado só roda em sandbox descartável, sem credenciais nem rede interna. Nunca `eval`/shell com saída do modelo. |
| ASI06 | **Memory & Context Poisoning** | Controlar quem escreve na memória e no RAG, registrar a origem de cada item, expirar memórias e aplicar autorização antes do retrieval. |
| ASI07 | **Insecure Inter-Agent Communication** | Autenticação mútua entre agentes (mTLS, tokens assinados), mensagens validadas por schema, nenhum agente confia cegamente em outro. |
| ASI08 | **Cascading Failures** | Limites de passos, custo e tempo. Circuit breakers e validação entre etapas, para que um erro ou alucinação não se propague. |
| ASI09 | **Human-Agent Trust Exploitation** | Confirmações que mostram exatamente a ação e os parâmetros. Deixar claro o que é gerado por IA. Evitar aprovação "em lote" de ações de risco. |
| ASI10 | **Rogue Agents** | Inventário de agentes e de suas permissões, logs de cada chamada de ferramenta, alertas de comportamento anômalo e um "botão de desligar" (revogar credenciais do agente). |

## Mapeamento rápido para o LLM Top 10

| Agentic | Relacionado no LLM Top 10 (2025) |
|---|---|
| ASI01 | LLM01 Prompt Injection |
| ASI02, ASI03 | LLM06 Excessive Agency |
| ASI04 | LLM03 Supply Chain |
| ASI05 | LLM05 Improper Output Handling |
| ASI06 | LLM04 Data and Model Poisoning, LLM08 Vector and Embedding Weaknesses |
| ASI08 | LLM10 Unbounded Consumption |
| ASI09 | LLM09 Misinformation |

> O mapeamento é uma aproximação deste handbook, não da OWASP. Para auditoria, use o documento oficial e a taxonomia *Agentic AI Threats and Mitigations* do mesmo projeto.
