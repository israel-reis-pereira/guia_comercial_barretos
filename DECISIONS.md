# REGISTRO CENTRAL DE DECISÕES DE ARQUITETURA (ADR — IES)

Este arquivo é a **fonte única de verdade** para todas as decisões arquiteturais estruturantes do **Israel Engineering System (IES)** e dos projetos derivados.

---

## Índice de Decisões

| ID | Data | Título | Status | Decisor |
| :--- | :--- | :--- | :---: | :--- |
| **ADR-001** | 2026-11-13 | Unificação dos Registros de Decisão exclusivamente em `DECISIONS.md` | Aprovado | Israel Silva dos Reis Pereira |
| **ADR-002** | 2026-11-13 | Arquitetura Modular em Três Camadas: Core, Studio e Client | Aprovado | Israel Silva dos Reis Pereira |
| **ADR-003** | 2026-11-13 | Implementação de Subagente Isolado para a Especialidade `validation` | Aprovado | Israel Silva dos Reis Pereira |
| **ADR-004** | 2026-11-13 | Adoção do Modelo dos Três Portões de Qualidade com `verify-build` | Aprovado | Israel Silva dos Reis Pereira |
| **ADR-005** | 2026-11-13 | Canonização da Nomenclatura das Skills no Padrão Antigravity CLI | Aprovado | Israel Silva dos Reis Pereira |

---

## Detalhamento das Decisões

### ADR-001: Unificação dos Registros de Decisão exclusivamente em `DECISIONS.md`
- **Contexto:** No exemplar auditado na Fase A, decisões de arquitetura eram registradas simultaneamente em `DECISIONS.md` e em uma tabela redundante em `docs/ARCHITECTURE.md`, gerando risco de divergência.
- **Decisão:** `DECISIONS.md` passa a ser o único repositório de decisões arquiteturais do projeto. `docs/ARCHITECTURE.md` mantém apenas uma referência a este arquivo.
- **Consequências:** Eliminação de duplicidade documental e garantia de histórico cronológico auditável.

### ADR-002: Arquitetura Modular em Três Camadas: Core, Studio e Client
- **Contexto:** O sistema atende a dois modelos de negócio distintos: produtos de autoria própria (que demandam a identidade visual rica do Astro-Rocket) e produtos para clientes (que exigem white-label e neutralidade estética).
- **Decisão:** O IES é dividido em:
  1. **IES Core:** universal (governança, regras, 8 skills, Zod, CVA, zero CLS, salvaguardas mecânicas).
  2. **IES Studio:** autoria própria (Design System Astro-Rocket, OKLCH Studio, tema dark, assinatura institucional).
  3. **IES Client:** white-label flexível (tokens neutros substituíveis, componentes sem vínculo com a marca do Astro-Rocket).
- **Consequências:** Reuso total de engenharia e governança sem contaminação visual em projetos de terceiros.

### ADR-003: Implementação de Subagente Isolado para a Especialidade `validation`
- **Contexto:** A execução de testes e aprovação de código pelo mesmo agente orquestrador que implementou a solução incorria em viés de confirmação (*confirmation bias*) e suscetibilidade a alucinações.
- **Decisão:** Implementar um subagente isolado em modo somente leitura dedicado exclusivamente à especialidade `validation`.
- **Consequências:** Garantia de auditoria técnica independente sem aumento exponencial no consumo de tokens para as demais especialidades.

### ADR-004: Adoção do Modelo dos Três Portões de Qualidade com `verify-build`
- **Contexto:** Compiladores modernos frequentemente retornam `exit code 0` mesmo quando há falhas críticas silenciosas (como objetos impressos como `[object Object]` ou binários vazios).
- **Decisão:** O IES adota três portões sequenciais:
  1. Portão 1: Verificação mecânica estrita (`tsc`, `lint`, `vitest`, `build` e `verify-build.mjs`).
  2. Portão 2: Auditoria de especialidade com subagente isolado (`validation` e `security-compliance`).
  3. Portão 3: Decisão humana final pelo desenvolvedor solo.
- **Consequências:** Erros são bloqueados mecanicamente antes de consumirem tempo de revisão humana ou de IA.

### ADR-005: Canonização da Nomenclatura das Skills no Padrão Antigravity CLI
- **Contexto:** Diretórios com prefixo numérico (`01-discovery/SKILL.md`) divergiam do campo `name: discovery` no frontmatter YAML, impedindo a resolução automática nativa do Google Antigravity CLI.
- **Decisão:** Todos os diretórios de skills passam a adotar o nome canônico idêntico ao campo `name` (`discovery/SKILL.md`, `architecture/SKILL.md`, etc.). A sequência metodológica de 1 a 8 permanece formalizada no `WORKFLOW.md`.
- **Consequências:** Compatibilidade total e nativa com o mecanismo de descoberta progressiva do Antigravity CLI.
