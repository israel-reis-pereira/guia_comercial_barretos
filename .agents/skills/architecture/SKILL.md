---
name: architecture
description: Define arquitetura de software, stack tecnológica, modelagem de dados, integrações, APIs e estrutura técnica do projeto. Usar em decisões técnicas ou mudanças estruturais.
---

# ARCHITECTURE (IES CORE)

**RESPONSABILIDADE:** Projetar a estrutura técnica sustentável, compatível e escalável para suportar os requisitos aprovados.

## 1. ESCOPO DE ANÁLISE
- Requisitos funcionais e não funcionais documentados em `docs/REQUIREMENTS.md`.
- Seleção justificada da stack: framework web, linguagem, runtime e bibliotecas fundamentais.
- Modelagem de dados: entidades, relacionamentos, esquemas de validação (ex.: Zod), persistência e indexação.
- Padrões de interface: Islands Architecture (Zero-JS por padrão), renderização híbrida (SSG / SSR / Serverless).
- Estrutura de módulos e integrações: autenticação, CMS / Headless CMS, APIs de terceiros, pagamentos e mensageria.
- Módulos avançados quando aplicável: Arquitetura Multi-tenant, Módulos de E-commerce, Busca Estática Fatiada (Pagefind).
- Custos operacionais, simplicidade de manutenção e independência de fornecedor (*vendor lock-in*).

## 2. PROCEDIMENTOS OPERACIONAIS
1. Analisar os requisitos aprovados e restrições de infraestrutura.
2. Definir a árvore de diretórios e padrões de isolamento de responsabilidade (ex.: `src/config/`, `src/components/`, `src/lib/`).
3. Modelar o esquema de dados e criar os schemas estáticos (ex.: Zod) para tipagem ponta a ponta.
4. Definir as fronteiras entre renderização estática e ilhas interativas no cliente.
5. Elaborar o diagrama de arquitetura e o fluxo de dados entre camadas.
6. Registrar todas as decisões arquiteturais estruturantes exclusivamente em `DECISIONS.md`.

## 3. ENTREGÁVEIS OBRIGATÓRIOS
- `docs/ARCHITECTURE.md`: Stack declarada (versões exatas), diagrama técnico, árvore de pastas e modelo de dados.
- `DECISIONS.md`: Registro formal da decisão de arquitetura inicial e suas justificativas (ADR).

## 4. CRITÉRIOS DE CONCLUSÃO E REGRAS INEGOCIÁVEIS
- Toda tecnologia escolhida deve ter justificativa técnica documentada vinculada a um requisito real.
- Não adotar frameworks ou bibliotecas por tendência; priorizar simplicidade e facilidade de manutenção para o desenvolvedor solo.
- Validada tecnicamente pela especialidade `development` antes de autorizar codificação em massa.
