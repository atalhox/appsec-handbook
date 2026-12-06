---
name: security-review
description: Revisa código, diffs ou PRs procurando vulnerabilidades (OWASP Top 10, API Top 10, LLM Top 10, segredos, supply chain) e entrega achados priorizados com correção. Use ao revisar um PR, auditar um módulo ou quando pedirem "revisão de segurança".
---

# Security review

Revise o código pedido procurando vulnerabilidades **reais e exploráveis**. Prefira poucos achados confirmados a muitos especulativos.

## 1. Defina o escopo
- PR/diff: `git diff <base>...HEAD` (ou os arquivos indicados). Revise o diff **e** o código que ele chama.
- Identifique as superfícies tocadas: rotas/handlers, autenticação, autorização, queries, chamadas de rede, uploads, parsing, templates, CI/CD, Dockerfile/IaC, dependências, integração com LLM.

## 2. Mapeie entradas e destinos perigosos
Para cada entrada externa (body, query, headers, cookies, arquivos, webhooks, respostas de APIs, saída de LLM), siga o fluxo até destinos perigosos:

| Destino | Risco | CWE |
|---|---|---|
| SQL/NoSQL raw | Injeção | 89 |
| `exec`, `spawn` com shell, `os.system`, `subprocess(shell=True)` | Injeção de comando | 78 |
| `eval`, `new Function`, `pickle`, `yaml.load` | Execução de código / desserialização | 94, 502 |
| `innerHTML`, `dangerouslySetInnerHTML`, `v-html`, templates sem escape | XSS | 79 |
| `fetch`/`requests` com URL controlável | SSRF | 918 |
| `fs` / `open` com caminho controlável | Path traversal | 22 |
| `redirect(url)` | Open redirect | 601 |
| Busca de objeto por ID sem filtro de dono | IDOR/BOLA | 639, 862 |

## 3. Verifique os controles
- **Autorização:** todo handler novo checa *quem* pode acessar *qual objeto*? `tenantId`/`role` vêm da sessão, não do cliente?
- **Autenticação:** rotas novas exigem login? Tokens validados (`alg`, `exp`, `aud`, `iss`)?
- **Segredos:** algo hard-coded? Variável `NEXT_PUBLIC_`/`VITE_` sensível? Segredos em log?
- **Cripto:** algoritmos da lista proibida (`guidelines/cryptography.md`)? `Math.random` para tokens?
- **Erros:** falham fechados? Vazam stack trace?
- **Dependências:** pacotes novos são legítimos (nome exato, mantidos)? Lockfile atualizado?
- **CI/CD:** actions sem SHA, `permissions` amplas, `${{ github.event.* }}` em `run:`, `pull_request_target`?
- **LLM:** saída do modelo vai para HTML, SQL ou shell sem tratamento? Ferramentas com privilégio excessivo? Conteúdo externo pode disparar ações?

## 4. Confirme antes de reportar
Para cada suspeita, responda: a entrada é **realmente** controlável pelo atacante? Existe validação ou controle anterior que já impede? Qual é o impacto concreto? Descarte o que não passar.

## 5. Formato do relatório

```markdown
## Resumo
<1–2 frases: risco geral e o que precisa ser corrigido antes do merge>

## Achados
### [ALTA] <título curto> (CWE-XXX, OWASP A0X)
- **Onde:** `caminho/arquivo.ts:42`
- **Problema:** <o que está errado>
- **Cenário de exploração:** <entrada concreta → resultado>
- **Correção:**
  ```<lang>
  <código corrigido>
  ```

## Observações (não bloqueantes)
- ...
```

Severidades: **CRÍTICA** (exploração remota sem autenticação, RCE, vazamento em massa), **ALTA** (IDOR, SQLi autenticada, XSS armazenado, segredo exposto), **MÉDIA** (requer condições específicas), **BAIXA** (hardening).

Se não houver achados, diga isso claramente e liste o que foi verificado.

Referências no repositório: `standards/`, `guidelines/`, `checklists/pr-review.md`.
