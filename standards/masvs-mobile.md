# OWASP MASVS (Mobile)

> Última revisão: 2026-12

Fonte: <https://mas.owasp.org/MASVS/>. Testes: [MASTG](https://mas.owasp.org/MASTG/).

| Grupo | Foco | Controles essenciais |
|---|---|---|
| **MASVS-STORAGE** | Armazenamento | Dados sensíveis só no Keychain (iOS) ou Keystore / EncryptedSharedPreferences (Android). Nada sensível em logs, backups, cache ou screenshots. |
| **MASVS-CRYPTO** | Criptografia | APIs nativas da plataforma. Chaves no hardware seguro. Nenhuma chave hard-coded no app. |
| **MASVS-AUTH** | Autenticação | Autenticação e autorização decididas no servidor. Biometria ligada a uma chave criptográfica, não a um booleano. |
| **MASVS-NETWORK** | Rede | TLS em tudo (ATS no iOS, Network Security Config no Android). Pinning apenas se houver plano de rotação. |
| **MASVS-PLATFORM** | Plataforma | Deep links e intents validados. WebViews sem JavaScript desnecessário e sem acesso a arquivos. Permissões mínimas. |
| **MASVS-CODE** | Código | Dependências atualizadas, validação de entrada, atualização forçada para versões vulneráveis. |
| **MASVS-RESILIENCE** | Anti-tampering | Detecção de root/jailbreak, ofuscação e integridade (Play Integrity / App Attest) quando o risco justificar. |
| **MASVS-PRIVACY** | Privacidade | Minimização de dados, transparência, consentimento e controle do usuário (LGPD). |

## Regra de ouro

**Tudo que está no app pode ser lido pelo atacante.** Chaves de API embutidas, regras de negócio no cliente e flags de "premium" locais serão extraídas. Segredos e decisões de segurança ficam no servidor.
