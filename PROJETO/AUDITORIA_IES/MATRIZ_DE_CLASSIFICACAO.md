# MATRIZ DE CLASSIFICAÇÃO DE PADRÕES — IES FASE B

**Data da Auditoria:** 13/11/2026  
**Finalidade:** Segregação sistemática entre padrões universais de engenharia, identidade visual característica e particularidades do produto Astro-Rocket para reuso estratégico no **IES (Israel Engineering System)**.  

---

## 1. Critérios de Classificação

Todos os achados extraídos do projeto Astro-Rocket foram categorizados rigorosamente nas quatro classes obrigatórias:

- **CATEGORIA A — Padrões Universais de Engenharia:** Boas práticas de arquitetura, estruturação, testes, acessibilidade e SEO aplicáveis a qualquer desenvolvimento web, próprio ou para clientes.
- **CATEGORIA B — Identidade Visual Astro-Rocket:** Linguagem visual, tokens, paletas, estética e tipografia característicos do starter Astro-Rocket, destinados a projetos de autoria própria (ex.: Guia Comercial de Barretos).
- **CATEGORIA C — Padrões de Implementação Reutilizáveis:** Estruturas de código, helpers, componentes lógicos e fluxos que podem ser adaptados para projetos próprios e de terceiros.
- **CATEGORIA D — Particularidades do Astro-Rocket:** Regras específicas do template, demonstrações e conteúdos que não devem ser generalizados sem justificativa.

---

## 2. Matriz Consolidada de Classificação

| Padrão / Recurso | Categoria | Projetos Próprios | Projetos de Clientes | Evidência no Código-Fonte |
| :--- | :---: | :---: | :---: | :--- |
| **Arquitetura Islands & Zero-JS por Padrão** | **A** | Sim | Sim | `package.json:57`, `astro.config.mjs` |
| **Configuração Centralizada em `src/config/`** | **A** | Sim | Sim | `src/config/site.config.ts`, `nav.config.ts` |
| **Internacionalização e i18n sem Hardcode** | **A** | Sim | Sim (quando multilingue) | `src/i18n/en.json`, `src/i18n/pt.json` |
| **Schemas Zod com Validação Estática** | **A** | Sim | Sim | `src/content.config.ts` |
| **Acessibilidade Universal (WCAG AA/AAA)** | **A** | Sim | Sim | `src/styles/tokens/primitives.css` |
| **Focus Rings Visíveis e Skip to Content** | **A** | Sim | Sim | `src/styles/global.css:223`, `BaseLayout.astro:322` |
| **Prevenção de CLS com Métricas de Fallback**| **A** | Sim | Sim | `src/styles/global.css:24-39` |
| **Preloads de Fontes Críticas no Head** | **A** | Sim | Sim | `src/layouts/BaseLayout.astro:98-99` |
| **SEO Otimizado (Separação `<title>` vs `og:title`)**| **A** | Sim | Sim | `src/components/seo/SEO.astro:48-49` |
| **Verificação Pós-Build de Caminhos com Falha** | **A** | Sim | Sim | `scripts/verify-build.mjs`, `AGENTS.md` |
| **Testes Unitários com Vitest** | **A** | Sim | Sim | `vitest.config.ts`, `src/__tests__/` |
| **Linter e Formatação com Tailwind Plugin** | **A** | Sim | Sim | `eslint.config.js`, `package.json:86` |
| **Cursor Pointer Universal em Controles** | **A** | Sim | Sim | `src/styles/global.css:1437-1441` |
| **Scroll-Padding em Saltos de Âncora** | **A** | Sim | Sim | `src/styles/global.css:178` |
| **Paleta Neutra OKLCH Grayscale (gray-0 a 950)**| **B** | Sim | Não (adaptar à marca) | `src/styles/tokens/primitives.css:12-23` |
| **Tema Dark "Studio" (Preto Frio + Indigo)** | **B** | Sim | Não (adaptar à marca) | `src/styles/themes/blue.css` |
| **Tipografia Outfit (Display) + Manrope (Body)**| **B** | Sim | Não (adaptar à marca) | `src/styles/tokens/typography.css:101-105` |
| **JetBrains Mono para Código/Técnico** | **B** | Sim | Opcional | `src/styles/tokens/typography.css:106` |
| **Padrão Zebra (`background` vs `secondary`)** | **B** | Sim | Adaptável | `src/layouts/PageLayout.astro:22-26` |
| **Sombras Tonalizadas com Matiz da Marca** | **B** | Sim | Não (usar marca própria) | `src/styles/themes/blue.css:116-122` |
| **Card com Efeito Hover Lift e Borda Brand** | **B** | Sim | Adaptável | `src/components/ui/data-display/Card/card.variants.ts` |
| **Translação de Ícones Setas em Hover (+0.25rem)**| **B** | Sim | Opcional | `src/styles/global.css:1382-1392` |
| **Badge com Glow / Halo no Hero** | **B** | Sim | Opcional | `src/styles/global.css:415-430` |
| **Media Shadow (Sombra Pesada no Light / Glow no Dark)**| **B** | Sim | Adaptável | `src/styles/global.css:1424-1433` |
| **Componentização com CVA e Utilitário `cn()`** | **C** | Sim | Sim | `src/lib/cn.ts`, `button.variants.ts` |
| **Dupla Implementação de Componentes (Astro + React)**| **C**| Sim | Sim | `src/components/ui/form/Button/` |
| **Paginação Pura em HTML com Janela Deslizante**| **C** | Sim | Sim | `src/components/blog/Pagination.astro` |
| **Busca Local com Indexação Pagefind** | **C** | Sim | Sim | `src/components/layout/SearchModal.astro` |
| **Menu VerticalTabs Responsivo (Vira Dropdown no Mobile)**| **C**| Sim | Sim | `src/components/ui/overlay/VerticalTabs/` |
| **Header Bar com Auto-Hide e Barra de Progresso**| **C**| Sim | Sim | `src/components/layout/Header.astro` |
| **Botão Voltar ao Topo com SVG Progress Ring** | **C** | Sim | Sim | `src/layouts/BaseLayout.astro:342-359` |
| **Banner de Consentimento LGPD com Google Consent v2**| **C**| Sim | Sim | `src/components/ui/overlay/ConsentBanner/` |
| **Dialog Acessível com Focus Trap e Escape Key**| **C**| Sim | Sim | `src/components/ui/overlay/Dialog/Dialog.astro` |
| **Motor de Scroll-Reveal via IntersectionObserver**| **C**| Sim | Sim | `src/layouts/BaseLayout.astro:464-607` |
| **Sincronização de Cor do Safari iOS (`data-bar-color`)**| **C**| Sim | Sim | `src/layouts/BaseLayout.astro:226-263` |
| **IDs Canônicos Desacoplados de Slugs (`uid`)** | **C** | Sim | Sim | `src/content.config.ts:39-45` |
| **Catálogo de 12 Temas Dinâmicos no Runtime** | **D** | Opcional | Não (apenas tema fixo) | `src/lib/themes.ts`, `src/styles/themes/` |
| **Efeito Canvas Matrix/Glitch (`LetterGlitch`)** | **D** | Opcional | Não (específico tech) | `src/components/effects/LetterGlitch.tsx` |
| **Feixes Decorativos `HeroGrid` e `HeroBeam`** | **D** | Sim | Opcional | `src/components/effects/HeroGrid.astro` |
| **Script de Ajuste de Concordância de URL de Demonstração**| **D**| Não | Não | `scripts/site-url-agreement.mjs` |
| **Teste de Contagem de Componentes Fixo (44)** | **D** | Não (adaptar ao repo) | Não | `src/__tests__/component-count.test.ts` |
| **Demonstração do Terminal Unix (`TerminalDemo`)**| **D**| Não (específico demo) | Não | `src/components/ui/marketing/TerminalDemo/` |

---

## 3. Diretrizes de Uso nos Cenários de Aplicação

### 3.1. Projetos de Autoria Própria (Ex.: Guia Comercial de Barretos)
- **O que herdar:**
  - 100% da **CATEGORIA A** (Padrões Universais de Engenharia).
  - 100% da **CATEGORIA B** (Identidade Visual Astro-Rocket: tema escuro Studio, paleta OKLCH, tipografia Outfit/Manrope, padrão zebra, elevações e botões característicos).
  - Componentes selecionados da **CATEGORIA C** (Paginação pura HTML, busca local Pagefind, Header com auto-hide, Banner de Consentimento LGPD).
- **Assinatura:** Assinatura de autoria "Desenvolvido por Israel Silva dos Reis Pereira" no rodapé conforme padrão do exemplar.

### 3.2. Projetos Desenvolvidos para Clientes
- **O que herdar:**
  - 100% da **CATEGORIA A** (Padrões Universais de Engenharia: Zod, zero CLS, acessibilidade, SEO, verify-build).
  - Componentes estruturais da **CATEGORIA C** (Mecanismo CVA, paginação acessível, modal acessível, formulários validados).
- **O que substituir obrigatoriamente:**
  - A **CATEGORIA B** (Identidade Visual Astro-Rocket) é **substituída** pela identidade visual, tipografia e cores institucionais do cliente.
  - A **CATEGORIA D** (Efeitos de glitch, terminal demo e seletor de 12 temas) é removida para manter a sobriedade corporativa do cliente.
- **Assinatura:** Inclusão de crédito de desenvolvimento conforme condições contratuais previamente acordadas.
