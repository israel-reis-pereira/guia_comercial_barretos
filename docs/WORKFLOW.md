# FLUXO OPERACIONAL DE ENGENHARIA (IES CORE)

Este documento descreve o fluxo de trabalho integrado entre as 8 especialidades do **Israel Engineering System (IES)**, o desenvolvedor solo e os agentes de IA.

---

## 1. A Esteira das 8 Especialidades

```mermaid
flowchart TD
    D1[1. discovery\nRequisitos, negócio e escopo MVP] --> A2[2. architecture\nStack, schemas Zod e modelagem técnica]
    A2 --> I3[3. infrastructure\nAmbientes, DNS, SSL e persistência estática]
    I3 --> Dev4[4. development\nImplementação frontend, backend e ilhas]
    Dev4 --> G1{Portão 1: Mecânico\nTypescript, Linter, Vitest, verify-build}
    G1 -- Falha --> Dev4
    G1 -- Sucesso --> V6[6. validation (Subagente Isolado)\nAuditoria independente de aceitação e A11y]
    V6 --> S5[5. security-compliance\nAuditoria LGPD e varredura de credenciais]
    S5 -- Falha de Regra --> Dev4
    S5 -- Aprovado --> G3{Portão 3: Decisão Humana\nAprovação do Desenvolvedor Solo}
    G3 -- Rejeitado --> Dev4
    G3 -- Aprovado --> R7[7. release\nPromoção de código e testes de fumaça]
    R7 --> M8[8. maintenance\nSustentação contínua, logs e incidentes]
    M8 -. Feedback / Novas Demandas .-> D1
```

## 2. Regras de Controle de Ciclos e Prevenção de Loops
1. **Limite de 2 Ciclos de Autocorreção:** Se o código submetido por `development` falhar no Portão 1 ou Portão 2, o agente tem permissão para realizar até **dois ciclos autônomos de correção**. Caso a falha persista após a segunda tentativa, a esteira é paralisada e o decisor humano é notificado imediatamente com a evidência técnica em `records/FAILURES.md`.
2. **Independência Estrita da Validação:** A especialidade `development` jamais valida ou aprova seu próprio trabalho. A revisão técnica é conduzida exclusivamente pelo subagente dedicado de `validation` em contexto isolado.
3. **Decisões Arquiteturais Centralizadas:** Toda e qualquer alteração de padrão ou tecnologia deve ser registrada no arquivo central `DECISIONS.md`.
