# INVENTÁRIO DO EXEMPLAR PROJETO — IES FASE A

**Data da Auditoria:** 13/11/2026  
**Diretório Auditado:** `C:\Users\Williarts\Documents\projetos_teste\Astro-Rocket\projeto_em_desenvolvimento\guia_negocio_barretos\PROJETO`  
**Status de Auditoria:** Concluída (100% dos arquivos inventariados em modo somente leitura)  

---

## 1. Visão Geral do Repositório

O diretório `PROJETO` representa o exemplar inicial de sistema de desenvolvimento com agentes de IA para projetos de software sob a metodologia do desenvolvedor solo.

A investigação identificou que o repositório é composto exclusivamente por **documentação estruturada, templates em Markdown e especificações de skills**. Não existem códigos-fonte de aplicação (TypeScript/JavaScript/HTML), dependências (`package.json`), executáveis ou testes automatizados neste diretório.

---

## 2. Árvore Estrutural Completa

```
PROJETO/
├── .agents/
│   └── skills/
│       ├── 01-discovery/
│       │   └── SKILL.md
│       ├── 02-architecture/
│       │   └── SKILL.md
│       ├── 03-infrastructure/
│       │   └── SKILL.md
│       ├── 04-development/
│       │   └── SKILL.md
│       ├── 05-security-compliance/
│       │   └── SKILL.md
│       ├── 06-validation/
│       │   └── SKILL.md
│       ├── 07-release/
│       │   └── SKILL.md
│       └── 08-maintenance/
│           └── SKILL.md
├── .claude/
│   ├── agents/          [vazio]
│   └── skills/          [vazio]
├── .github/
│   ├── agents/          [vazio]
│   ├── prompts/         [vazio]
│   └── copilot-instructions.md
├── docs/
│   ├── AI-RESEARCH.md
│   ├── ARCHITECTURE.md
│   ├── BUSINESS.md
│   ├── CLIENT.md
│   ├── INFRASTRUCTURE.md
│   ├── OPERATIONS.md
│   ├── REFERENCES.md
│   ├── REQUIREMENTS.md
│   ├── SECURITY.md
│   └── WORKFLOW.md
├── prompts/
│   ├── 01-new-project.prompt.md
│   ├── 02-task.prompt.md
│   ├── 03-investigation.prompt.md
│   └── 04-release.prompt.md
├── records/
│   ├── FAILURES.md
│   ├── FEEDBACK.md
│   └── VALIDATIONS.md
├── .env.example
├── AGENTS.md
├── CHANGELOG.md
├── CLAUDE.md
├── DECISIONS.md
├── PROJECT.md
├── README.md
└── STATUS.md
```

**Totais Quantitativos:**
- **Diretórios:** 16 (sendo 4 diretórios vazios: `.claude/agents`, `.claude/skills`, `.github/agents`, `.github/prompts`).
- **Arquivos:** 28 arquivos (todos em formato Markdown ou texto plano).
- **Scripts executáveis:** 0.
- **Configurações MCP:** 0.
- **Hooks configurados:** 0.

---

## 3. Inventário Detalhado de Arquivos

| Caminho Relativo | Tamanho | Categoria | Finalidade Declarada |
| :--- | :--- | :--- | :--- |
| `AGENTS.md` | 2.341 bytes | Orquestração / Regras | Instrução central da equipe técnica de IA e regras gerais do projeto |
| `CLAUDE.md` | 222 bytes | Ponto de Entrada | Redirecionamento para leitura do `AGENTS.md` para assistentes Claude |
| `.github/copilot-instructions.md` | 179 bytes | Ponto de Entrada | Redirecionamento para leitura do `AGENTS.md` para GitHub Copilot |
| `README.md` | 434 bytes | Documentação | Instruções gerais de início e regras contra armazenamento de segredos |
| `PROJECT.md` | 414 bytes | Template de Dados | Ficha cadastral com escopo, cliente e modelo de negócio |
| `STATUS.md` | 438 bytes | Rastreamento | Checklist de fases do projeto e pendências em andamento |
| `CHANGELOG.md` | 935 bytes | Rastreamento | Registro cronológico de alterações relevantes |
| `DECISIONS.md` | 218 bytes | Governança | Registro de decisões estruturais e arquiteturais (ADR) |
| `.env.example` | 399 bytes | Configuração | Exemplo de variáveis de ambiente (sem segredos reais) |
| `.agents/skills/01-discovery/SKILL.md` | 903 bytes | Skill Especializada | Levantamento de requisitos, MVP, escopo e viabilidade |
| `.agents/skills/02-architecture/SKILL.md` | 868 bytes | Skill Especializada | Definição de stack, banco, arquitetura e integrações |
| `.agents/skills/03-infrastructure/SKILL.md` | 1.016 bytes | Skill Especializada | Hospedagem, DNS, SSL, servidores, backup e migrações |
| `.agents/skills/04-development/SKILL.md` | 912 bytes | Skill Especializada | Implementação de código, interfaces, CRUD e APIs |
| `.agents/skills/05-security-compliance/SKILL.md` | 956 bytes | Skill Especializada | Auditoria de segurança, LGPD e análise de vulnerabilidades |
| `.agents/skills/06-validation/SKILL.md` | 893 bytes | Skill Especializada | Testes manuais, auditoria funcional e aprovação de entrega |
| `.agents/skills/07-release/SKILL.md` | 941 bytes | Skill Especializada | Homologação, publicação em produção e checklist de rollout |
| `.agents/skills/08-maintenance/SKILL.md` | 950 bytes | Skill Especializada | Monitoramento pós-publicação, triagem de erros e incidentes |
| `docs/AI-RESEARCH.md` | 1.029 bytes | Governança | Procedimento e matriz de ferramentas de pesquisa com IA |
| `docs/ARCHITECTURE.md` | 940 bytes | Especificação | Documento detalhado da arquitetura técnica da solução |
| `docs/BUSINESS.md` | 781 bytes | Especificação | Modelo de negócio, monetização e estratégia de aquisição |
| `docs/CLIENT.md` | 1.019 bytes | Especificação | Cadastro do cliente, canal de comunicação e aprovações formais |
| `docs/INFRASTRUCTURE.md` | 1.410 bytes | Especificação | Inventário detalhado de servidores, DNS, SSL, custos e backups |
| `docs/OPERATIONS.md` | 986 bytes | Operação | Procedimentos de monitoramento, RTO/RPO e resposta a incidentes |
| `docs/REFERENCES.md` | 735 bytes | Governança | Fontes oficiais, normas técnicas e legislação consultada |
| `docs/REQUIREMENTS.md` | 916 bytes | Especificação | Matriz de requisitos funcionais, não funcionais e regras |
| `docs/SECURITY.md` | 1.284 bytes | Governança | Controles de segurança, políticas de acesso e conformidade LGPD |
| `docs/WORKFLOW.md` | 3.086 bytes | Governança | Fluxo padrão de trabalho, matriz de validação cruzada e regras |
| `prompts/01-new-project.prompt.md` | 404 bytes | Template de Prompt | Roteiro para iniciar um novo projeto |
| `prompts/02-task.prompt.md` | 422 bytes | Template de Prompt | Roteiro para executar uma tarefa em pequenas etapas |
| `prompts/03-investigation.prompt.md` | 565 bytes | Template de Prompt | Roteiro de diagnóstico de causa raiz para falhas |
| `prompts/04-release.prompt.md` | 520 bytes | Template de Prompt | Checklist guiado para autorização e preparação de release |
| `records/FAILURES.md` | 369 bytes | Registro | Histórico de falhas, severidade (P0-P3) e ações corretivas |
| `records/FEEDBACK.md` | 290 bytes | Registro | Histórico de feedbacks de clientes/usuários |
| `records/VALIDATIONS.md` | 293 bytes | Registro | Histórico de execuções de testes e seus status (PASS/FAIL) |

---

## 4. Skills Encontradas

O exemplar possui **8 skills estruturadas**, todas armazenadas sob `.agents/skills/<num>-<nome>/SKILL.md`:

1. **`discovery`** (`.agents/skills/01-discovery/SKILL.md`): Focada na transição de ideias em requisitos funcionais, escopo MVP e critérios de aceite.
2. **`architecture`** (`.agents/skills/02-architecture/SKILL.md`): Focada na seleção de tecnologias, modelagem de dados e desenho de fluxos técnicos.
3. **`infrastructure`** (`.agents/skills/03-infrastructure/SKILL.md`): Focada em provedores de nuvem, servidores, DNS, SSL, banco e rotinas de backup.
4. **`development`** (`.agents/skills/04-development/SKILL.md`): Focada em transformar especificações em código executável em pequenas entregas.
5. **`security-compliance`** (`.agents/skills/05-security-compliance/SKILL.md`): Focada na auditoria de conformidade LGPD, gestão de segredos e classificação de risco.
6. **`validation`** (`.agents/skills/06-validation/SKILL.md`): Focada na verificação independente e execução do método de teste (PASS/FAIL/BLOCKED).
7. **`release`** (`.agents/skills/07-release/SKILL.md`): Focada no checklist de homologação, publicação segura e rollback.
8. **`maintenance`** (`.agents/skills/08-maintenance/SKILL.md`): Focada em monitoramento contínuo, triagem de incidentes (P0-P3) e manutenção preventiva.

---

## 5. Agents Encontrados

- **Arquivos de Agentes Customizados:** Nenhum arquivo encontrado. As pastas `.claude/agents` e `.github/agents` estão completamente vazias (**CONFIRMADO**).
- **Modelo de Atuação Declarado:** O papel de "equipe multidisciplinar" é exercido por um **único agente orquestrador geral**, orientado pelo arquivo `AGENTS.md`, que assume dinamicamente as personas/especialidades descritas nas 8 skills (**CONFIRMADO**).

---

## 6. Rules Encontradas

Não foram identificadas pastas de regras nativas (como `.agents/rules/` ou `.gemini/rules/`). As regras estão distribuídas em três camadas textuais:
1. **Regras Globais:** Localizadas na seção `## REGRAS` de `AGENTS.md` (10 regras fundamentais de conduta).
2. **Regras Específicas de Especialidade:** Presentes na seção `VALIDAR:` e `SEGURANÇA:` de cada `SKILL.md`.
3. **Regras Documentais:** Declaradas na seção `REGRAS:` no rodapé de cada arquivo em `docs/` e `CHANGELOG.md`.

---

## 7. Hooks e Configurações MCP Encontrados

- **Hooks:** Não identificado na análise (**CONFIRMADO**). Não há `hooks.json` nem scripts executáveis disparados por eventos de ciclo de vida.
- **MCP Servers:** Não identificado na análise (**CONFIRMADO**). Não há `mcp_config.json`, `.mcp.json` ou declarações de ferramentas MCP configuradas no repositório.

---

## 8. Dependências e Referências Cruzadas

O ecossistema interno de referências documentais possui os seguintes vínculos observados:
- `CLAUDE.md` e `.github/copilot-instructions.md` apontam para `AGENTS.md`.
- `README.md` aponta para `AGENTS.md`, `PROJECT.md` e `STATUS.md`.
- `AGENTS.md` referencia as 8 skills em `.agents/skills/` e os registros em `records/` (`FAILURES.md`, `FEEDBACK.md`, `VALIDATIONS.md`), além de `DECISIONS.md`.
- `docs/WORKFLOW.md` estabelece a esteira sequencial que liga as 8 skills e define a matriz de validação cruzada entre elas.
- Os prompts em `prompts/` servem como orquestradores de entrada, acionando sequencialmente pares de skills (ex.: `01-new-project.prompt.md` ativa `discovery` e depois `architecture`).
