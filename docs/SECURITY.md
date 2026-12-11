# SEGURANÇA DA INFORMAÇÃO E LGPD (IES CORE)

**Projeto:** [Nome do Projeto]  
**Auditoria Realizada por:** Especialidade `security-compliance`  

---

## 1. Mapeamento de Dados e Conformidade LGPD
| Dado Pessoal Coletado | Finalidade Específica | Base Legal (Art. 7º LGPD) | Prazo de Retenção | Mecanismo de Exclusão |
| :--- | :--- | :--- | :--- | :--- |
| Nome e Email | Contato e suporte ao cliente | Consentimento / Execução de Contrato | Duração da relação contratual | Solicitação via canal de privacidade |
| Endereço IP / Logs | Segurança e prevenção a fraudes | Cumprimento de Obrigação Legal | 6 meses (Marco Civil da Internet) | Rotatividade automática de logs |

## 2. Matriz de Avaliação de Riscos
| ID | Descrição do Risco | Severidade | Impacto | Ação de Mitigação | Risco Residual |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **SEC-01** | Exposição de credenciais em repositório | Crítico | Comprometimento total da infraestrutura | Injeção via variáveis de ambiente + hook `check-secrets.mjs` | Baixo |
| **SEC-02** | Injeção de script em campos de busca | Alto | Roubo de sessão ou manipulação de DOM | Sanitização estrita com Zod e escape nativo do framework | Baixo |

## 3. Gestão de Consentimento e Cookies
- Classificação de cookies: Essenciais (estritamente necessários), Analíticos e Marketing.
- Bloqueio preventivo de scripts de terceiros antes do aceite explícito pelo usuário (Google Consent Mode v2).
