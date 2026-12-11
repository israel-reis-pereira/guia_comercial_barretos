---
name: security-compliance
description: Audita segurança de código, conformidade com a LGPD, credenciais, segredos, permissões, privacidade e dependências vulneráveis. Usar antes de homologações ou releases.
---

# SECURITY & COMPLIANCE (IES CORE)

**RESPONSABILIDADE:** Identificar, auditar, classificar e mitigar riscos de segurança, vulnerabilidades de código e inconformidades regulatórias de privacidade.

## 1. ESCOPO DE ANÁLISE
- **Auditoria de Segredos:** Varredura estrita em repositórios Git, arquivos Markdown, JSONs e logs para impedir o vazamento acidental de chaves de API, senhas, tokens ou URLs de bancos.
- **Conformidade LGPD:**
  - Identificação de dados pessoais e dados pessoais sensíveis coletados.
  - Vinculação de cada dado coletado a uma base legal expressa (Art. 7º da LGPD) e finalidade legítima.
  - Auditoria de mecanismos de consentimento, cookies e scripts de terceiros (Google Tag Manager, Analytics).
  - Procedimentos operacionais para atendimento aos direitos dos titulares (acesso, correção, revogação e exclusão).
- **Segurança de Aplicação (OWASP Top 10):**
  - Sanitização de entradas e prevenção contra Cross-Site Scripting (XSS) e injeções.
  - Configuração de cabeçalhos HTTP seguros (Content-Security-Policy, HSTS, X-Frame-Options, Referrer-Policy).
  - Princípio do Menor Privilégio em permissões de banco e APIs.
- **Vulnerabilidades de Dependências:**
  - Varredura de pacotes e dependências de terceiros (`pnpm audit`).

## 2. PROCEDIMENTOS OPERACIONAIS
1. Inspecionar o código e a infraestrutura à procura de dados sensíveis e credenciais expostas.
2. Analisar todos os fluxos de entrada de dados de usuários e validar as bases legais da LGPD.
3. Classificar os riscos encontrados na matriz de severidade: Baixo, Médio, Alto ou Crítico.
4. Elaborar recomendações de remediação imediatas e de longo prazo.
5. Registrar os achados no documento central de segurança.

## 3. ENTREGÁVEIS OBRIGATÓRIOS
- `docs/SECURITY.md`: Matriz de riscos preenchida com Evidência, Severidade, Impacto, Ação de Mitigação e Risco Residual.

## 4. CRITÉRIOS DE CONCLUSÃO E REGRAS INEGOCIÁVEIS
- **Tolerância Zero para Segredos no Repositório:** A presença de qualquer chave de API, credencial ou string de conexão em arquivos versionados barra imediatamente qualquer avanço.
- Não declarar conformidade com a LGPD por presunção; toda coleta de dados deve ter comprovação documental de necessidade e base legal.
- Riscos classificados como **Crítico** ou **Alto** impedem a promoção do código para homologação ou produção até sua completa mitigação.
