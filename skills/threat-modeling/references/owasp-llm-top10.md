<!-- Cópia gerada de standards/owasp-llm-top10.md por tools/sync_skill_references.py. Não edite aqui. -->

# OWASP Top 10 for LLM Applications (2025)

> Última revisão: 2026-12

Fonte: <https://genai.owasp.org/llm-top-10/>

Para agentes (planejamento, ferramentas, memória, MCP), veja também o [Agentic Top 10 (2026)](https://github.com/atalhox/appsec-handbook/blob/main/standards/owasp-agentic-top10.md) e o guia [`guidelines/ai-agents.md`](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/ai-agents.md).

| # | Risco | Como prevenir |
|---|---|---|
| LLM01 | **Prompt Injection** | Separar instruções de dados. Tratar todo conteúdo externo (web, documentos, e-mails, resultados de ferramentas) como não confiável. Confirmação humana para ações sensíveis. Não depender só do prompt como controle. |
| LLM02 | **Sensitive Information Disclosure** | Não colocar dados que o usuário não pode ver no contexto. Filtrar PII. Aplicar autorização antes do retrieval, não depois. |
| LLM03 | **Supply Chain** | Modelos, datasets e plugins de fontes confiáveis. Verificar hashes. Não carregar pesos com pickle de fontes desconhecidas (prefira safetensors). |
| LLM04 | **Data and Model Poisoning** | Controlar a origem dos dados de treino, fine-tuning e RAG. Revisar o que entra na base de conhecimento. |
| LLM05 | **Improper Output Handling** | Saída do modelo é entrada não confiável: escapar antes de renderizar (XSS), nunca executar direto como SQL, shell ou código. |
| LLM06 | **Excessive Agency** | Ferramentas com menor privilégio, escopo mínimo e sem ações destrutivas sem aprovação. Credenciais do usuário, não de super-admin. |
| LLM07 | **System Prompt Leakage** | Assuma que o system prompt vai vazar. Nada de segredos ou regras de autorização nele. |
| LLM08 | **Vector and Embedding Weaknesses** | Controle de acesso por documento/tenant no vector store. Isolar índices de clientes diferentes. |
| LLM09 | **Misinformation** | Citar fontes (grounding), deixar claro o que é gerado por IA, revisão humana em decisões importantes. |
| LLM10 | **Unbounded Consumption** | Rate limit por usuário, limite de tokens por requisição, orçamento por cliente, timeouts. |

## Padrões de arquitetura

- **Dual LLM / quarentena:** um modelo sem ferramentas lê o conteúdo não confiável e entrega só dados estruturados para o modelo com ferramentas.
- **Human-in-the-loop:** envio de e-mail, pagamento, exclusão e mudança de permissão sempre pedem confirmação.
- **Allowlist de ferramentas e destinos:** o agente só chama URLs e domínios aprovados (evita exfiltração por links e imagens).
- **Saídas estruturadas:** peça JSON validado por schema em vez de texto livre quando a saída alimenta código.

## Exemplo: renderizar saída do modelo

```tsx
// ❌ XSS via resposta do modelo
<div dangerouslySetInnerHTML={{ __html: llmOutput }} />

// ✅ Markdown renderizado com sanitização e sem HTML bruto
import ReactMarkdown from "react-markdown";
<ReactMarkdown skipHtml>{llmOutput}</ReactMarkdown>
```
