<!-- Cópia gerada de templates/incident-response.md por tools/sync_skill_references.py. Não edite aqui. -->

# Runbook: resposta a incidentes de segurança

> Última revisão: 2026-12
>
> Baseado em [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Adapte contatos e ferramentas ao seu time. **Imprima ou deixe acessível fora dos sistemas que podem estar comprometidos.**

## Contatos

| Papel | Nome | Contato | Substituto |
|---|---|---|---|
| Líder do incidente | | | |
| Engenharia/infra | | | |
| Jurídico / DPO (encarregado LGPD) | | | |
| Comunicação | | | |
| Fornecedores críticos (nuvem, auth) | | | |

## Severidade

| Nível | Exemplos | Resposta |
|---|---|---|
| **SEV1** | Vazamento de dados pessoais confirmado, invasão ativa, ransomware | Imediata, 24/7, toda a liderança |
| **SEV2** | Segredo de produção exposto, vulnerabilidade crítica explorável | Em até 1 h |
| **SEV3** | Vulnerabilidade sem exploração conhecida, tentativa bloqueada | Próximo dia útil |

## 1. Detecção e triagem

- [ ] Abra o canal do incidente (`#inc-AAAAMMDD-nome`) e um documento de linha do tempo.
- [ ] Defina o líder do incidente e a severidade.
- [ ] Registre: o que foi observado, quando, por quem, quais sistemas.
- [ ] **Preserve evidências** antes de mudar algo: logs, snapshots de disco/memória, cópias de artefatos.

## 2. Contenção

- [ ] **Revogue/rotacione** credenciais possivelmente expostas (ver [secrets-management](https://github.com/atalhox/appsec-handbook/blob/main/guidelines/secrets-management.md)).
- [ ] Isole sistemas afetados (security groups, desligar instâncias, bloquear contas).
- [ ] Bloqueie IPs/indicadores no WAF.
- [ ] Encerre as sessões ativas dos usuários afetados, se aplicável.

## 3. Erradicação

- [ ] Identifique a causa raiz e o vetor de entrada.
- [ ] Corrija a vulnerabilidade e remova persistência (backdoors, chaves, usuários criados).
- [ ] Verifique se o mesmo problema existe em outros sistemas.

## 4. Recuperação

- [ ] Restaure a partir de fontes confiáveis (imagens limpas, backups verificados).
- [ ] Monitoramento reforçado por um período definido.
- [ ] Confirme o funcionamento normal antes de encerrar.

## 5. Comunicação e obrigações legais

- [ ] Envolva jurídico/DPO cedo se houver dados pessoais.
- [ ] **LGPD:** avalie se o incidente pode causar risco ou dano relevante aos titulares. Se sim, comunique à ANPD e aos titulares no prazo da regulamentação vigente (Resolução CD/ANPD nº 15/2024).
- [ ] Clientes/contratos com cláusula de notificação.
- [ ] Comunicação pública revisada por jurídico e comunicação.

## 6. Pós-incidente (em até 5 dias úteis)

- [ ] Postmortem **sem culpados**: linha do tempo, causa raiz, o que funcionou, o que não funcionou.
- [ ] Ações corretivas com responsável e prazo.
- [ ] Atualize este runbook, os alertas e o threat model.
