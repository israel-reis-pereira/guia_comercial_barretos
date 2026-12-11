# MAPA DE DEPENDÊNCIAS E RELACIONAMENTOS — IES FASE A

**Data da Análise:** 13/11/2026  
**Objeto:** Pasta `PROJETO` (`C:\Users\Micro\Documents\projetos_teste\Astro-Rocket\projeto_em_desenvolvimento\guia_negocio_barretos\PROJETO`)  
**Metodologia:** Mapeamento estruturado de entradas, saídas, validações e dependências cruzadas  

---

## 1. Fluxo Sequencial do Ciclo de Vida do Software

O exemplar define um pipeline de 8 etapas, operando de forma estritamente sequencial na ida, mas com capacidade de retrocesso em caso de falha (`FAIL`) ou bloqueio (`BLOCKED`):

```mermaid
flowchart TD
    Start([Novo Projeto / Mudança]) --> S1[01. DISCOVERY\nRequisitos, MVP e Viabilidade]
    S1 --> DecisionEscopo{Escopo Aprovado\npelo Cliente?}
    DecisionEscopo -- Não --> S1
    DecisionEscopo -- Sim --> S2[02. ARCHITECTURE\nStack, Modelagem e Estrutura]
    S2 --> S3[03. INFRASTRUCTURE\nAmbientes, DNS, SSL e Bancos]
    S2 --> S5[05. SECURITY & COMPLIANCE\nLGPD, Acessos e Riscos]
    S3 & S5 --> S4[04. DEVELOPMENT\nImplementação em Pequenas Entregas]
    S4 --> S6[06. VALIDATION\nTestes Independentes e Aceite]
    S6 --> DecisionTestes{Testes\nAprovados?}
    DecisionTestes -- FAIL / Correção --> S4
    DecisionTestes -- PASS --> DecisionRelease{Decisor Humano\nAutoriza Release?}
    DecisionRelease -- Não --> S6
    DecisionRelease -- Sim --> S7[07. RELEASE\nHomologação, Deploy e Rollout]
    S7 --> S8[08. MAINTENANCE\nMonitoramento e Incidentes P0-P3]
    S8 -- Correção de Incidente --> S6
```

---

## 2. Matriz de Validação Cruzada Independente

O princípio mais inovador identificado no exemplar é a **proibição de autoaprovação**:  
> *"Uma skill não pode aprovar a própria entrega como única evidência."* (`docs/WORKFLOW.md:37`)

```mermaid
flowchart LR
    subgraph Executores
        E_Disc[Discovery]
        E_Arch[Architecture]
        E_Infra[Infrastructure]
        E_Dev[Development]
        E_Sec[Security-Compliance]
        E_Val[Validation]
        E_Rel[Release]
        E_Maint[Maintenance]
    end

    subgraph Validadores
        V_Humano[Responsável + Cliente]
        V_Dev[Development]
        V_Sec[Security-Compliance]
        V_Val[Validation]
        V_ArchSec[Architecture + Security]
        V_ValInfra[Validation + Infrastructure]
    end

    E_Disc -->|Requisitos & MVP| V_Humano
    E_Arch -->|Stack & Modelagem| V_Dev
    E_Infra -->|Ambientes & DNS| V_Sec
    E_Dev -->|Código & CRUD| V_Val
    E_Sec -->|Matriz de Riscos| V_Val
    E_Val -->|Revisão Crítica| V_ArchSec
    E_Rel -->|Checklist de Deploy| V_ValInfra
    E_Maint -->|Correção de Falhas| V_Val
```

### Detalhamento da Matriz de Validação

| Especialidade Executora | Especialidade Validadora | Objeto da Validação | Critério de Aprovação (`PASS`) |
| :--- | :--- | :--- | :--- |
| **`discovery`** | **Responsável + Cliente** | Requisitos e MVP | Requisitos claros, escopo aceito e orçamento aprovado |
| **`architecture`** | **`development`** | Stack, APIs e Pastas | Viabilidade prática, simplicidade e ausência de overengineering |
| **`infrastructure`** | **`security-compliance`** | Provedores, DNS e SSL | Menor privilégio, sem dados sensíveis expostos, persistência segura |
| **`development`** | **`validation`** | Código, CRUD e Regras | Funcionalidade atestada, critérios de aceite cumpridos, sem regressão |
| **`security-compliance`**| **`validation`** | Controles LGPD | Evidências reais de consentimento, retenção e criptografia |
| **`validation`** | **`architecture` + `security`**| Relatório de Testes | Cobertura dos fluxos críticos conforme o nível de risco |
| **`release`** | **`validation` + `infrastructure`**| Checklist de Deploy | Backup executado, rollback disponível, ambiente real operacional |
| **`maintenance`** | **`validation`** | Patches e Hotfixes | Reprodução comprovada, causa raiz sanada, reteste aprovado |

---

## 3. Relação entre Prompts, Skills e Documentos

Os templates de prompt em `prompts/` funcionam como portas de entrada operacionais, orquestrando quais skills são acionadas e quais documentos são consumidos e gerados:

```mermaid
flowchart TD
    P1[prompts/01-new-project.prompt.md] -->|1. Ativa| S_Disc[discovery]
    P1 -->|2. Ativa| S_Arch[architecture]
    S_Disc <--> D_Req[docs/REQUIREMENTS.md]
    S_Disc <--> D_Bus[docs/BUSINESS.md]
    S_Arch <--> D_Arc[docs/ARCHITECTURE.md]

    P2[prompts/02-task.prompt.md] -->|Ativa| S_Dev[development]
    P2 -->|Ativa| S_Val[validation]
    S_Dev <--> D_Req
    S_Dev <--> D_Arc
    S_Val --> R_Val[records/VALIDATIONS.md]

    P3[prompts/03-investigation.prompt.md] -->|Ativa| S_Maint[maintenance]
    P3 -->|Ativa| S_Val
    S_Maint --> R_Fail[records/FAILURES.md]
    S_Maint --> D_Ops[docs/OPERATIONS.md]

    P4[prompts/04-release.prompt.md] -->|Ativa| S_Rel[release]
    P4 -->|Ativa| S_Val
    S_Rel <--> D_Infra[docs/INFRASTRUCTURE.md]
    S_Rel --> C_Log[CHANGELOG.md]
```

---

## 4. Mapeamento de Conflitos e Sobreposições

A auditoria identificou três pontos críticos de atrito entre artefatos do exemplar:

```mermaid
flowchart LR
    subgraph Conflito 1: Registro de Decisões
        A1[AGENTS.md:19] -->|Instrui gravar em| F1[DECISIONS.md]
        A2[docs/WORKFLOW.md:86] -->|Instrui gravar em| F2[docs/ARCHITECTURE.md]
    end

    subgraph Conflito 2: Publicação vs Infraestrutura
        S_Infra[03-infrastructure] -->|Gerencia| T1[DNS, SSL, Backup, Migração]
        S_Rel[07-release] -->|Também gerencia| T1
    end

    subgraph Conflito 3: Tecnologia Legada
        S_Arch[02-architecture] & S_Dev[04-development] -->|Mencionam legados| T2[WooCommerce / Multisite]
        Astro[Astro-Rocket] -->|Exige arquitetura moderna| T3[SSG / Islands / Tailwind / Zod]
    end
```

### Análise de Risco dos Conflitos
1. **Conflito de Decisões (ADR):** Risco de documentações divergentes onde um desenvolvedor consulta `DECISIONS.md` e outro consulta `docs/ARCHITECTURE.md`.  
   *Resolução IES:* Consolidar em `DECISIONS.md`.
2. **Conflito Infra vs. Release:** Indefinição sobre qual skill executa o backup e provisionamento de DNS durante a janela de lançamento.  
   *Resolução IES:* `infrastructure` provisiona antecipadamente; `release` valida o estado e promove o tráfego.
3. **Contaminação por Tecnologia Específica:** A menção direta a WooCommerce/WordPress limita a reutilização do sistema para projetos modernos baseados em Astro, React ou Node.js.  
   *Resolução IES:* Abstrair para "Plataformas de E-commerce" e "Serviços de Conteúdo".

---

## 5. Pontos de Parada Obrigatória (Decisores Humanos)

O modelo garante que o agente autônomo nunca execute ações de risco ou impacto financeiro sem autorização humana formal:

| Ponto de Parada | Decisão Humana Requerida | Evidência de Desbloqueio |
| :--- | :--- | :--- |
| **Após Discovery** | Aprovação de escopo, orçamento e viabilidade | `docs/CLIENT.md` (campo `escopo: aprovado`) |
| **Mudança Estrutural** | Aprovação de custos de novas tecnologias/APIs | Registro formal em `DECISIONS.md` |
| **Persistência de Falha** | Decisão após 2 ciclos consecutivos de falha técnica | Registro em `records/FAILURES.md` com orientação humana |
| **Pré-Release** | Autorização irrevogável de deploy em produção | Registro de janela e responsável em `prompts/04-release.prompt.md` |
| **Tratamento de Dados** | Aprovação de riscos residuais ou impactos de LGPD | Campo `risco_aceito` aprovado em `docs/SECURITY.md` |
