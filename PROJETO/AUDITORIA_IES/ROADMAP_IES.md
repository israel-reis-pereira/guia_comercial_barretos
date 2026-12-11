# ROADMAP ESTRATÉGICO PARA CONSTRUÇÃO DO IES (FASE 2)

**Documento:** Planejamento e Arquitetura do **IES — Israel Engineering System**  
**Data:** 13/11/2026  
**Status:** Proposta Fundamentada nas Auditorias da Fase A (`PROJETO`) e Fase B (`Astro-Rocket`)  
**Autoridade:** Arquiteto de Software Sênior, Engenheiro de Plataforma e Especialista em Orquestração de IA  

---

## 1. Visão do IES — Israel Engineering System

O **IES** será o sistema operacional e metodológico unificado de engenharia de software para o desenvolvedor solo. Ele não é uma biblioteca de código isolada nem apenas um repositório de documentação: é o ecossistema que conecta a **governança de agentes de IA** (descoberta no exemplar `PROJETO`) à **excelência técnica de frontend, performance e acessibilidade** (extraída do `Astro-Rocket`).

### A Equação Fundamental do IES:
$$\text{IES} = \underbrace{\text{Governança de Agentes + Validação Cruzada}}_{\text{Origem: PROJETO}} + \underbrace{\text{Padrões de Engenharia + Design System Reutilizável}}_{\text{Origem: Astro-Rocket}}$$

---

## 2. Diagnóstico de Transição: O que Preservar, Corrigir e Descartar

### 2.1. O que Já Existe e Deve Ser Preservado (**CONFIRMADO**)
1. **A Esteira em 8 Especialidades:** A divisão funcional entre `discovery`, `architecture`, `infrastructure`, `development`, `security-compliance`, `validation`, `release` e `maintenance` provou-se cirúrgica e lógica.
2. **O Princípio da Validação Cruzada Independente:** A regra fundamental de que *uma especialidade não pode validar a própria entrega como única evidência* deve permanecer como pilar central do IES.
3. **Mecanismo de Controle de Falhas (2 Ciclos):** Limitar o agente a 2 ciclos de autocorreção antes de acionar o decisor humano evita loops infinitos e desperdício de tokens de contexto.
4. **Governança Documental:** Os registros operacionais em `records/` (`FAILURES.md`, `FEEDBACK.md`, `VALIDATIONS.md`) e `CHANGELOG.md` devem ser mantidos como o diário de bordo auditável de cada projeto.
5. **Critérios de Parada Humana:** O desenvolvedor solo retém o controle absoluto sobre aprovação de escopo, alterações de custos e autorização irrevogável de release em produção.

### 2.2. O que Precisa Ser Corrigido (**CONFIRMADO**)
1. **Unificação dos Registros de Decisão (ADR):** Eliminar a duplicidade entre `DECISIONS.md` e a tabela `ADR` de `docs/ARCHITECTURE.md`. O IES adotará exclusivamente `DECISIONS.md` como repositório de decisões arquiteturais.
2. **Delimitação de Fronteiras entre `infrastructure` e `release`:**
   - `infrastructure` passa a ser responsável pelo *provisionamento e sustentação estática* (servidores, DNS base, certificados SSL, bancos e rotinas de backup periódicas).
   - `release` passa a ser responsável pelo *processo de promoção de código* (checagem de variáveis de produção, validação de build, virada de tráfego e teste de fumaça pós-deploy).
3. **Limpeza de Artefatos Fantasmas:** Descartar as pastas vazias `.claude/agents`, `.claude/skills`, `.github/agents` e `.github/prompts`.

### 2.3. O que Precisa Ser Reorganizado para Compatibilidade com Antigravity CLI (**RECOMENDADO**)
1. **Nomenclatura Canônica das Skills:**
   - No exemplar: `.agents/skills/01-discovery/SKILL.md` (o prefixo numérico no diretório difere do campo `name: discovery` no frontmatter, o que pode causar falhas de resolução no CLI).
   - Proposta IES: `.agents/skills/discovery/SKILL.md`, `.agents/skills/architecture/SKILL.md`, mantendo a ordem numérica indicada na documentação e em `WORKFLOW.md`.
2. **Generalização Agnóstica:**
   - Remover termos herdados de legados ("WooCommerce", "multisite") presentes em `02-architecture/SKILL.md` e `04-development/SKILL.md`.
   - Substituir por conceitos universais: "Módulo de E-commerce", "Arquitetura Multi-tenant", "Headless CMS".

---

## 3. Arquitetura Modular do IES

Para atender com clareza aos dois modelos de negócio (produtos próprios vs. produtos para clientes), o IES será dividido em três camadas modulares:

```mermaid
graph TD
    subgraph IES_CORE["CAMADA 1: IES CORE (Universal)"]
        R_Univ[Regras Globais AGENTS.md]
        S_8[Esteira das 8 Skills Canonizadas]
        P_Eng[Padrões de Engenharia do Astro-Rocket\nZod + CVA + SEO + Verify-Build + A11y]
        H_Gov[Governança: DECISIONS + CHANGELOG + Records]
    end

    subgraph IES_STUDIO["CAMADA 2: IES STUDIO (Projetos Próprios)"]
        DS_Rocket[Design System Astro-Rocket Completo\nOutfit + Manrope + Tema Studio Dark + Zebra]
        Effects[Feixes Arquiteturais HeroGrid/HeroBeam]
        Sign[Assinatura Israel Silva dos Reis Pereira]
    end

    subgraph IES_CLIENT["CAMADA 3: IES CLIENT (Projetos de Clientes)"]
        DS_Custom[Tokens & Identidade Visual do Cliente]
        Custom_Comp[Componentes Adaptados à Marca]
        Client_Gov[Termos Contratuais & Créditos Regulados]
    end

    IES_CORE --> IES_STUDIO
    IES_CORE --> IES_CLIENT
```

### 3.1. IES Core (Camada Universal Compartilhada)
Compartilhada por **todos os projetos** sem exceção:
- Padrões universais de engenharia (Zod, CVA com `cn()`, HTML puro para paginação, zero CLS, skip to content).
- Salvaguardas mecânicas de build (`verify-build.mjs`).
- Framework de validação cruzada independente e controle de falhas em records.
- Configurações centralizadas (`src/config/`).

### 3.2. IES Studio (Módulo de Autoria Própria)
Destinado a projetos próprios (ex.: **Guia Comercial de Barretos**):
- Design System Astro-Rocket completo (tipografia Outfit/Manrope, paletas OKLCH Studio, elevações e sombras matizadas).
- Padrão zebra estrutural e feixes decorativos de fundo.
- Assinatura institucional de autoria no rodapé.

### 3.3. IES Client (Módulo White-Label para Terceiros)
Destinado a projetos desenvolvidos para clientes:
- Camada de tokens de cor e tipografia substituível pela identidade visual do cliente.
- Remoção de particularidades estéticas específicas do Astro-Rocket (remoção deLetterGlitch, terminal demo, etc.).
- Assinatura de desenvolvimento no rodapé condicionada a aprovação contratual.

---

## 4. Distribuição de Responsabilidades nos Mecanismos do Antigravity

Para não sobrecarregar o contexto nem criar artefatos redundantes, cada necessidade técnica será alocada no mecanismo nativo correto do Google Antigravity CLI:

| Mecanismo Antigravity | O que Deve Conter | Justificativa Técnica |
| :--- | :--- | :--- |
| **Rules (`AGENTS.md` e `.agents/rules/*.md`)** | Invariantes inegociáveis, restrições de segurança, regras de contraste WCAG, proibições de hardcode de segredos e regras de commits. | São injetadas pelo agente de forma contínua ou condicional sem necessidade de invocação manual. |
| **Skills (`.agents/skills/<name>/SKILL.md`)** | Procedimentos passo a passo, runbooks operacionais das 8 especialidades (Discovery, Architecture, etc.), checklists de validação e guias de migração. | Princípio da divulgação progressiva (*progressive disclosure*): apenas o nome e descrição ocupam contexto até que a skill seja chamada. |
| **Subagents (Agentes Customizados)** | Um subagente dedicado e isolado para **Validação e Revisão de Código** (`code-reviewer` ou `validator`). | Evita o viés de confirmação: o subagente roda em um contexto separado com ferramentas somente leitura para testar a entrega do agente principal. |
| **Hooks (`hooks.json`)** | 1. `pre-tool-call`: Varredura em tempo real para impedir escrita acidental de strings parecidas com chaves de API em arquivos `.md` ou `.json`.<br>2. `post-build`: Execução automática de `node scripts/verify-build.mjs`. | Garantia mecânica determinística independente da atenção da LLM. |
| **MCP Servers (`mcp_config.json`)** | Servidor local SQLite / Postgres para inspeção de esquemas de banco (na Fase de Backend) e leitor de documentação offline. | Mantém o ambiente isolado e seguro sem conexões desnecessárias durante o desenvolvimento frontend. |

---

## 5. Matriz Aprimorada de Validação Cruzada (Mecânica + IA)

No exemplar inicial, a validação era estritamente textual. O IES integrará **verificações mecânicas automatizadas** extraídas do Astro-Rocket:

```mermaid
flowchart TD
    subgraph Desenvolvimento
        Dev[development implementa tarefa]
    end

    subgraph Portão_1["Portão 1: Verificação Mecânica (Sem IA)"]
        TC[astro check / TypeScript]
        Lint[eslint . & prettier --check]
        Tests[vitest run -- Testes Unitários]
        Build[astro build]
        Verify[node scripts/verify-build.mjs]
    end

    subgraph Portão_2["Portão 2: Verificação de Especialidade (IA Isolada)"]
        Val_Skill[Subagente / Skill validation]
        Sec_Skill[Skill security-compliance]
    end

    subgraph Portão_3["Portão 3: Decisão Humana"]
        Human[Aprovação do Proprietário]
    end

    Dev --> TC --> Lint --> Tests --> Build --> Verify
    Verify -- Falha Mecânica --> Dev
    Verify -- Sucesso Mecânico --> Val_Skill
    Val_Skill --> Sec_Skill
    Sec_Skill -- Falha de Regra/Segurança --> Dev
    Sec_Skill -- Aprovado com Evidência --> Human
    Human --> Deploy([Publicação em Produção])
```

---

## 6. Lacunas que Exigem Decisões Humanas Antes da Fase 2

Antes do início da construção efetiva das camadas do IES, o proprietário deve deliberar sobre:

1. **Estrutura de Subagentes:** Deseja utilizar subagentes isolados para validação cruzada (maior confiabilidade contra alucinações, com custo ligeiramente superior de tokens) ou prefere manter o agente solo orquestrador com troca de personas?  
   *Recomendação do Arquiteto:* Adotar 1 subagente isolado somente para a especialidade `validation`.
2. **Padrão de Armazenamento do IES:** O IES deverá ser mantido em um repositório central independente (ex.: `C:\Users\Micro\Documents\projetos_teste\Astro-Rocket\projeto_em_desenvolvimento\IES_CORE`) com capacidade de ser linkado/copiado para novos projetos, ou permanecerá incorporado diretamente na pasta de cada projeto?  
   *Recomendação do Arquiteto:* Criar um repositório matriz do IES e um script de inicialização para novos projetos.
3. **Escopo do Guia Comercial de Barretos:** Validar formalmente se o primeiro produto a ser desenvolvido sobre o IES será o Guia de Barretos e confirmar a adoção integral da **Camada IES Studio**.

---

## 7. Critérios de Sucesso para a Próxima Missão (Fase 2)

A segunda missão (Construção do IES) deverá executar:
- Criação física das 8 Skills canonizadas em conformidade com o CLI do Antigravity.
- Implementação das Rules modulares (`AGENTS.md` e regras de segurança).
- Criação dos templates de configuração do Design System (tokens CSS nativos e Tailwind v4).
- Montagem do checklist e scripts de verificação pós-build (`verify-build`).
- Documentação do manual do desenvolvedor do IES.
