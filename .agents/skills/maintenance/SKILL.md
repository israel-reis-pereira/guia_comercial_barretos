---
name: maintenance
description: Monitora produção, investiga incidentes, analisa feedback de usuários, corrige falhas, atualiza dependências e mantém estabilidade pós-lançamento.
---

# MAINTENANCE (IES CORE)

**RESPONSABILIDADE:** Sustentar a aplicação após a publicação em produção, monitorando a integridade do sistema, gerenciando incidentes e aplicando correções preventivas e corretivas.

## 1. ESCOPO DE MONITORAMENTO CONTÍNUO
- Disponibilidade global e tempo de resposta (Uptime e TTFB).
- Taxas de erro HTTP (4xx e 5xx) em logs de produção.
- Validade de domínios e certificados SSL/TLS.
- Integridade do banco de dados e rotinas de restauração periódica de backups.
- Varredura de segurança contra dependências obsoletas ou com CVEs publicadas (`pnpm audit`).
- Indexação e rastreamento de SEO técnico (Google Search Console).
- Custos de nuvem e limites de quotas contratadas.
- Coleta e categorização de chamados de suporte e feedback de usuários em `records/FEEDBACK.md`.

## 2. PROCEDIMENTOS DE INVESTIGAÇÃO DE INCIDENTES (MÉTODO EM 7 PASSOS)
1. **Reproduzir ou Coletar Evidência:** Isolar os passos exatos que produzem o erro ou extrair o log de execução completo.
2. **Identificar a Causa Raiz:** Auditar o código, banco ou infraestrutura sem presumir conclusões superficiais.
3. **Avaliar Impacto no Negócio:** Medir quantos usuários ou transações são afetados.
4. **Classificar a Prioridade:**
   - **P0 (Crítico):** Sistema indisponível, perda de dados ou incidente de segurança/LGPD. Resolução imediata.
   - **P1 (Alto):** Funcionalidade essencial paralisada sem alternativa viável.
   - **P2 (Médio):** Falha parcial ou inconsistência com solução de contorno disponível.
   - **P3 (Baixo):** Ajuste estético, pequena melhoria de usabilidade ou dúvida operacional.
5. **Propor Correção com Foco Preventivo:** Definir solução de contenção rápida e correção definitiva para evitar reincidência.
6. **Testar Rigorosamente:** Submeter a correção aos Portões 1 e 2 de validação antes de qualquer promoção.
7. **Registrar o Histórico de Aprendizado:** Documentar causa, impacto e solução em `records/FAILURES.md`.

## 3. ENTREGÁVEIS OBRIGATÓRIOS
- `records/FAILURES.md`: Registro detalhado de incidentes com data, severidade, causa raiz, correção e ações preventivas.
- `records/FEEDBACK.md`: Log categorizado de sugestões e apontamentos de clientes e usuários.

## 4. CRITÉRIOS DE CONCLUSÃO E REGRAS INEGOCIÁVEIS
- Nenhuma correção de incidente entra em produção sem passar pelo ciclo de validação e reteste aprovado.
- Limitar o agente a no máximo 2 tentativas de correção autônoma antes de acionar o decisor humano.
- Todo incidente P0 ou P1 exige registro formal obrigatório de aprendizado em `records/FAILURES.md`.
