---
name: secret-leak-response
description: Conduz a resposta a um segredo vazado (chave de API, token, senha, chave privada) encontrado no código, no histórico do Git, em logs ou em mensagens, na ordem certa - revogar primeiro, investigar uso, limpar e prevenir. Use quando o gitleaks, o secret scanning ou uma pessoa apontar uma credencial exposta.
---

# Resposta a segredo vazado

Guias de apoio em `references/` (dentro desta skill): `references/secrets-management.md` e `references/incident-response.md`.

**Regra principal:** um segredo que saiu do lugar está comprometido. Apagar o commit **não** resolve: forks, clones, caches, logs de CI e o próprio GitHub já têm a cópia. A ordem abaixo importa.

## Antes de começar

- **Não exiba o segredo** na conversa, em logs, issues ou commits. Refira-se a ele por tipo, arquivo e linha, com o valor mascarado (`sk_live_…a1b2`).
- Ações como revogar credenciais, reescrever histórico e `git push --force` são difíceis de desfazer e podem quebrar produção: **descreva o plano e peça confirmação** a quem pediu antes de executá-las. Revogar no provedor normalmente só a pessoa responsável consegue fazer.

## 1. Identifique

- Que tipo de segredo é e de qual provedor (AWS, GCP, GitHub, Stripe, banco de dados...)?
- Que ambiente e que permissões ele tem? (produção é SEV2 ou SEV1 pelo `references/incident-response.md`)
- Onde apareceu e desde quando: `git log -S '<trecho não sensível>' --all --oneline` mostra o primeiro commit. O repositório é público? Houve fork?
- Onde mais ele pode estar: outros repositórios, imagens Docker, artefatos e logs de CI, wikis, chats.

## 2. Revogue ou rotacione (imediatamente)

- Gere uma credencial nova com o **escopo mínimo** e atualize-a no gerenciador de segredos.
- Faça o deploy de quem usa a credencial.
- **Revogue a antiga** no provedor. Confirme que ela não funciona mais.
- Se a credencial dava acesso a outras credenciais (ex.: chave de nuvem com acesso ao Secrets Manager), trate essas também como expostas.

## 3. Investigue o uso

- Logs de auditoria do provedor desde o primeiro commit com o segredo (CloudTrail, GCP Audit Logs, logs de acesso da API, log de auditoria da organização no GitHub).
- Procure acessos de IPs, regiões ou user agents incomuns, criação de recursos, mudanças de permissão, leitura de dados.
- Se houver sinal de uso indevido: abra incidente formal (`references/incident-response.md`) e envolva jurídico/DPO se houver dados pessoais (LGPD).

## 4. Limpe

- Remova o segredo do código e passe a ler de variável de ambiente ou do gerenciador de segredos. Acrescente `.env.example` com valores fictícios.
- Reescrever o histórico (`git filter-repo`) é **opcional** depois da revogação e exige coordenação com todo o time (todos precisam reclonar). Para repositórios públicos, peça ao GitHub a remoção de caches de PRs/views se necessário.
- Apague artefatos e logs de CI que contenham o valor.

## 5. Previna

- gitleaks no pre-commit e no CI; secret scanning e push protection ligados no GitHub.
- Credenciais de curta duração (OIDC, roles) no lugar de chaves fixas.
- Se o vazamento veio de um padrão (ex.: `.env` sem `.gitignore`, segredo em `NEXT_PUBLIC_*`), corrija a causa em todos os repositórios.

## Saída

Um relatório curto:

```markdown
## Segredo exposto: <tipo, mascarado>
- Onde: <arquivo:linha, commit, desde AAAA-MM-DD>; repositório <público/privado>
- Permissões: <o que a credencial permitia>
- Status: revogado em <data/hora> por <quem> | PENDENTE (ação de <quem>)
- Uso indevido: <não encontrado / encontrado: resumo> (logs de <período> verificados)
- Limpeza: <feito / pendente>
- Prevenção: <ações e responsáveis>
```
