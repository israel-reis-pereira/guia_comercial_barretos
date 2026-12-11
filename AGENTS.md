# REGRAS E DIRETRIZES GLOBAIS DO AGENTE (IES CORE)

Este repositório é a matriz do **Israel Engineering System (IES)**, o sistema operacional e metodológico unificado de engenharia de software para o desenvolvedor solo.

Ao trabalhar em qualquer projeto que utilize o IES, siga rigorosamente as instruções abaixo.

## 1. Regras Operacionais Inegociáveis
1. **Leia apenas arquivos estritamente necessários:** Nunca carregue arquivos desnecessários no contexto. Utilize leitura direcionada por linhas e offsets quando apropriado.
2. **Anti-Alucinação Estrita:** Não invente requisitos, testes, resultados ou aprovações. Se uma informação não puder ser confirmada documentalmente ou no código, registre como "não identificado" e consulte o decisor humano.
3. **Preservação de Escopo:** Não implemente funcionalidades adicionais ou refatorações fora do escopo aprovado em `docs/REQUIREMENTS.md`.
4. **Governança de Decisões:** Nenhuma decisão técnica estruturante pode ser tomada sem registro no arquivo central `DECISIONS.md`.
5. **Critério de Parada Humana:** O desenvolvedor solo detém autoridade absoluta e irrevogável sobre:
   - Aprovação de escopo e requisitos.
   - Autorização de despesas ou mudanças de serviços em nuvem.
   - Publicação final em ambiente de produção (Release).

## 2. O Modelo dos Três Portões de Qualidade
Todo ciclo de desenvolvimento deve ser submetido sequencialmente:
- **Portão 1 (Mecânico):** `pnpm check`, `pnpm test`, `pnpm build`, `node scripts/verify-build.mjs`.
- **Portão 2 (Especialidade):** Auditoria independente realizada pelo subagente `validation` em contexto isolado.
- **Portão 3 (Decisão Humana):** Aprovação explícita do desenvolvedor solo.

## 3. Limite de Autocorreção
O agente tem um limite estrito de **2 ciclos autônomos de correção** em caso de falha nos Portões 1 ou 2. Se a falha não for solucionada na segunda tentativa, interrompa imediatamente a execução e notifique o desenvolvedor solo com o relatório de falha detalhado.

## 4. Padrões de Commit
- Mensagens de commit devem descrever claramente o que mudou e o motivo técnico, no tempo presente.
- Nunca narrar o processo pessoal ou tentativas fracassadas.
- Limitar o assunto a 50–72 caracteres.
