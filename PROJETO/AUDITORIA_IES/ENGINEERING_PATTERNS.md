# PADRÕES DE ENGENHARIA DO ASTRO-ROCKET — IES FASE B

**Data da Extração:** 13/11/2026  
**Fonte Auditada:** Projeto Astro-Rocket (`C:\Users\Williarts\Documents\projetos_teste\Astro-Rocket`)  
**Metodologia:** Extração analítica do código-fonte real em modo somente leitura  

---

## 1. Visão Geral da Arquitetura Técnica

O Astro-Rocket (v2.6.0) é construído sobre o framework **Astro 7 (Astro 5.x/7.x core)**, integrado com **Tailwind CSS v4** (via `@tailwindcss/vite`), **React 19**, **TypeScript 5.7** e **Zod**. Ele implementa a **Islands Architecture** (Arquitetura de Ilhas) com renderização estática por padrão (`output: 'static'`), reservando funções serverless (`prerender = false`) apenas para rotas de API essenciais (`/api/contact` e `/api/newsletter`).

Todos os padrões identificados a seguir foram comprovados diretamente no código-fonte e classificados quanto à fidelidade (**CONFIRMADO**, **INFERIDO**, **RECOMENDADO**).

---

## 2. Catálogo de Padrões de Engenharia

### 2.1. Organização do Projeto e Configuração Centralizada
- **Evidência:** Diretório [src/config/](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/config/) com arquivos `site.config.ts`, `nav.config.ts`, `i18n.config.ts`, `consent.config.ts`, `branding.ts`.
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** Todas as decisões e parâmetros do site (nome, logos, rotas de menu, limites de paginação, provedores de comentários e regras de privacidade) residem em `src/config/`. Os componentes de apresentação consomem essas configurações sem acoplamento direto com variáveis de ambiente.
- **Contextos de Reutilização:** Essencial para qualquer projeto (próprio ou de cliente). Permite customizar uma aplicação inteira editando apenas arquivos de configuração tipados.
- **Limitações:** Exige disciplina para não dispersar constantes mágicas dentro dos componentes `.astro`.
- **Adaptações:** Manter o padrão em novos projetos criando uma pasta `config/` ou módulo de configuração unificado.

### 2.2. Separação Estrita entre Apresentação e Textos (i18n Centralizado)
- **Evidência:** Arquivos [src/i18n/en.json](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/i18n/en.json), `src/i18n/pt.json` e helper `src/i18n/index.ts`.
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** Nenhuma página ou componente visual possui strings de interface codificadas em seu corpo (`hard-coded`). Títulos, rótulos de botões, textos de acessibilidade (`aria-label`, `alt`, `placeholder`) e mensagens de erro são lidos via função `t('chave.caminho', locale)`.
- **Contextos de Reutilização:** Projetos multilíngues ou projetos que necessitem de fácil revisão editorial de copy sem necessidade de commits no código dos componentes.
- **Limitações:** Adicionar uma nova chave exige atualização sincronizada em todos os arquivos de idiomas para evitar falha no fallback mid-page (testado por `i18n-coverage.test.ts`).
- **Adaptações:** Mesmo em projetos monolíngues, adotar um dicionário de mensagens isolado desacopla a equipe de design/marketing do código de frontend.

### 2.3. Catálogo de Componentes com Rastreabilidade Machine-Readable
- **Evidência:** Arquivo [component-registry.json](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/component-registry.json) e teste [src/__tests__/component-count.test.ts](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/__tests__/component-count.test.ts).
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** Um arquivo JSON central cataloga rigorosamente todos os 44 componentes da interface, suas categorias, dependências internas e arquivos associados. Um teste unitário falha imediatamente se a contagem real divergir da documentação ou do README.
- **Contextos de Reutilização:** Essencial para governança de Design Systems e sistemas baseados em agentes de IA, pois permite que assistentes consultem o registro antes de criar componentes redundantes.
- **Limitações:** Requer manutenção contínua no registro ao criar novos componentes.
- **Adaptações:** Tornar o registro uma regra universal para o IES.

### 2.4. Gestão de Variantes com CVA e Utilitário `cn()`
- **Evidência:** Arquivo [src/lib/cn.ts](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/lib/cn.ts) e todos os arquivos `*.variants.ts` (ex.: `button.variants.ts`, `card.variants.ts`).
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** O utilitário `cn(...inputs)` combina `clsx` e `tailwind-merge` para resolver precedência de classes Tailwind sem conflitos no DOM. As variações visuais (tamanho, cor, estado) são declaradas via `class-variance-authority` (CVA), permitindo `compoundVariants` matemáticas para casos combinados (ex.: `icon: true` com `size: 'sm'` aplicando `h-8 w-8 px-0`).
- **Contextos de Reutilização:** Padrão universal para componentes UI em qualquer stack moderna com Tailwind CSS.
- **Limitações:** Dependência das bibliotecas `class-variance-authority`, `clsx` e `tailwind-merge`.
- **Adaptações:** Preservar a mesma assinatura `cn()` em todos os projetos frontend do IES.

### 2.5. Polimorfismo e Dupla Implementação (Astro + React)
- **Evidência:** Componentes em [src/components/ui/](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/components/ui/) que fornecem simultaneamente `Button.astro` e `Button.tsx`.
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** Componentes estáticos e de navegação utilizam arquivos `.astro` gerando zero JavaScript no bundle do cliente. Quando um componente precisa ser usado dentro de uma ilha interativa React (ex.: `Toast.tsx` ou formulário reativo), existe a versão `.tsx` correspondente, importando exatamente as mesmas regras de `button.variants.ts`. Além disso, botões com `href` renderizam nativamente como tag `<a>` com detecção automática de links externos (`rel="noopener noreferrer"`).
- **Contextos de Reutilização:** Aplicações Astro híbridas que misturam páginas estáticas ultrarrápidas com ilhas ricas em React ou Vue.
- **Limitações:** Manter duas implementações exige sincronização de APIs.
- **Adaptações:** Em projetos puramente React ou Next.js, adota-se apenas a implementação `.tsx`.

### 2.6. Coleções de Conteúdo com Validação Zod e IDs Canônicos
- **Evidência:** Arquivo [src/content.config.ts](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/content.config.ts) e `src/lib/post-links.ts`.
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** O conteúdo estruturado (artigos do blog, projetos de portfólio, ferramentas da stack, faqs) é modelado via Content Layer API do Astro com schemas Zod estritos. Um diferencial de engenharia é o uso de `uid` (identificador canônico kebab-case desvinculado do slug da URL), permitindo que links internos (`<PostLink>`) continuem funcionando mesmo se o autor renomear o título ou o slug do artigo.
- **Contextos de Reutilização:** Qualquer site orientado a conteúdo, portfólio, documentação técnica ou diretório de empresas (como o Guia Barretos).
- **Limitações:** Exige tipagem e frontmatter válido; erros de schema barram o build propositalmente.
- **Adaptações:** Adotar Zod para validação em tempo de compilação de todas as coleções de dados do IES.

### 2.7. Paginação Pura em HTML (Zero-JS) com Janela Deslizante
- **Evidência:** Componente [src/components/blog/Pagination.astro](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/components/blog/Pagination.astro) e helper [src/lib/blog.ts](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/lib/blog.ts).
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** A paginação é renderizada inteiramente no servidor como elementos `<a>` puros com `rel="prev"` e `rel="next"`. Apresenta uma janela deslizante calculada de 5 páginas (`buildWindow`). Quando um controle está desabilitado (ex.: voltar na página 1), o componente renderiza um elemento `<span>` com `aria-hidden="true"` e opacidade reduzida, em vez de um link morto `<a>` sem `href`, garantindo que leitores de tela não encontrem links inacessíveis.
- **Contextos de Reutilização:** Padrão ouro para SEO e acessibilidade em qualquer listagem paginada da web.
- **Limitações:** Requer geração estática de rotas de página (`/page/[page]`) ou paginação com query parameters no servidor.
- **Adaptações:** Reproduzir a mesma lógica `buildWindow` e estrutura HTML em projetos de clientes.

### 2.8. Busca Local Offline com Indexação Pagefind
- **Evidência:** Componente [src/components/layout/SearchModal.astro](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/components/layout/SearchModal.astro) e dependência dev `pagefind`.
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** Em vez de depender de servidores de busca pagos (como Algolia) ou de carregar índices JSON gigantescos na memória do navegador, o projeto utiliza **Pagefind** para gerar índices fatiados estáticos após o build. A busca é rápida, consome banda sob demanda, funciona offline e não tem custo operacional.
- **Contextos de Reutilização:** Portais de conteúdo, blogs corporativos, guias comerciais locais e documentações.
- **Limitações:** Exige que a busca seja executada pós-build sobre os arquivos HTML gerados.
- **Adaptações:** Excelente padrão para projetos estáticos e de baixo custo de hospedagem.

### 2.9. Mecanismo de Scroll-Reveal Desacoplado via IntersectionObserver
- **Evidência:** Script inline em [src/layouts/BaseLayout.astro](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/layouts/BaseLayout.astro:464) e classes em [src/styles/global.css](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/styles/global.css:1167).
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** O efeito de subida suave de cartões e blocos de texto não depende de bibliotecas pesadas de animação (como Framer Motion ou GSAP). É gerenciado por uma função autoexecutável com `IntersectionObserver` que adiciona a classe `.is-visible`. Para o título do Hero (elemento de LCP), a animação atua unicamente no `transform` (`hero-rise`) mantendo a opacidade em 100% desde o frame 0, evitando penalidades de tempo de renderização no Core Web Vitals.
- **Contextos de Reutilização:** Animações elegantes de entrada para landing pages e sites institucionais.
- **Limitações:** Elementos ocultos por JavaScript requerem cuidado caso o usuário desative JS (o script é inline e o fallback padrão deixa o conteúdo visível).
- **Adaptações:** Padrão reutilizável em CSS puro e vanilla JS para o IES.

### 2.10. Otimização Avançada de Fontes e Prevenção de Layout Shift (Zero CLS)
- **Evidência:** Declarações `@font-face` em [src/styles/global.css](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/styles/global.css:24) e preloads em [src/layouts/BaseLayout.astro](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/layouts/BaseLayout.astro:98).
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** As fontes web variáveis (`Outfit` e `Manrope`) são pré-carregadas no `<head>` via `<link rel="preload">`. Para cobrir o milissegundo antes do carregamento, fallbacks métricos sobre a fonte Arial utilizam `ascent-override`, `descent-override` e `size-adjust` para que o tamanho da caixa de texto do fallback seja matematicamente idêntico ao da fonte final, eliminando tremores de layout (CLS).
- **Contextos de Reutilização:** Qualquer site focado em pontuação 100 no Google Lighthouse e conforto de leitura.
- **Limitações:** Requer cálculo prévio das métricas das fontes utilizadas.
- **Adaptações:** Regra de ouro de engenharia de frontend para todos os projetos do IES.

### 2.11. Arquitetura de SEO e Compartilhamento Social Sem Redundâncias
- **Evidência:** Componente [src/components/seo/SEO.astro](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/src/components/seo/SEO.astro).
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** O componente diferencia `pageTitle` de `socialTitle`. No `<title>`, anexa o nome do site (`${title} — ${siteConfig.name}`). No `og:title`, omite o nome do site, pois plataformas como LinkedIn, Facebook e X já exibem o `og:site_name` separadamente em uma linha dedicada. Essa inteligência preserva cerca de 16 caracteres em caixas de preview social que truncam aos 60 caracteres.
- **Contextos de Reutilização:** Padrão universal para marketing digital e SEO em qualquer plataforma web.
- **Limitações:** Nenhuma.
- **Adaptações:** Reutilizar o componente ou lógica em todos os projetos futuros.

### 2.12. Salvaguarda Pós-Build e Verificação de Caminhos com Falha
- **Evidência:** Script [scripts/verify-build.mjs](file:///C:/Users/Williarts/Documents/projetos_teste/Astro-Rocket/scripts/verify-build.mjs) e regra em `AGENTS.md`.
- **Classificação:** **CONFIRMADO**
- **Funcionamento Observado:** O script pós-build não confia apenas no código de saída do compilador (`exit code 0`). Ele varre o diretório gerado (`dist/`), inspeciona os arquivos HTML à procura de erros silenciosos (como objetos impressos como string `[object Object]`), mede o tamanho mínimo de favicons e assets binários e verifica magic bytes. O princípio estabelece: *"Um teste não está pronto até ter falhado de propósito uma vez"*.
- **Contextos de Reutilização:** CI/CD de projetos em produção e esteiras de entrega contínua.
- **Limitações:** Requer scripts Node executados no ambiente pós-compilação.
- **Adaptações:** Incorporar o script `verify-build` como etapa padrão de qualidade no IES.

---

## 3. Síntese dos Padrões Extraídos

Os 12 padrões acima constituem uma base de engenharia de software madura, moderna e comprovada em produção. Eles operam em perfeita harmonia com o objetivo do IES: fornecer padrões robustos que garantem notas máximas de performance (100 no Lighthouse), SEO técnico impecável, acessibilidade nativa e sustentabilidade de código para um desenvolvedor solo.
