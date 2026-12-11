# INVARIANTES DE ENGENHARIA DO IES (UNIVERSAL)

Estes invariantes são obrigatórios e inegociáveis para qualquer projeto construído com o **Israel Engineering System (IES)**:

## 1. Arquitetura Islands & Zero-JS por Padrão
- Páginas e componentes estáticos devem ser construídos em `.astro`, gerando zero JavaScript no cliente.
- Interatividade rica deve ser isolada em ilhas (`.tsx` com React ou componentes leves) com diretivas de hidratação explícitas (`client:visible`, `client:idle`).

## 2. Configurações Centralizadas
- Nenhuma constante mágica, rota de menu, parâmetro de paginação ou credencial pública deve ficar dispersa nos componentes.
- Toda configuração deve residir em arquivos tipados em `src/config/` (ex.: `site.config.ts`, `nav.config.ts`, `consent.config.ts`).

## 3. Desacoplamento Estrito de Conteúdo e Interface
- Textos de interface, mensagens de erro, botões e labels de acessibilidade (`aria-label`, `alt`, `placeholder`, `title`) devem ser consumidos via `t()` dos arquivos em `src/i18n/`.
- Adicionar uma chave de texto exige sua declaração em todos os idiomas configurados para evitar falhas no fallback.

## 4. Tipagem Estrita e Schemas com Zod
- Todas as coleções de dados, requisições de API e formulários devem ser validados em tempo de compilação com **Zod**.
- Coleções de dados devem utilizar identificadores canônicos desacoplados de slugs mutáveis (`uid`).

## 5. Gestão de Variantes com CVA e `cn()`
- A composição de classes utilitárias CSS deve usar obrigatoriamente a função auxiliar `cn()` (`clsx` + `tailwind-merge`).
- Variações visuais (tamanhos, cores, estados) devem ser definidas com `class-variance-authority` (CVA).

## 6. Prevenção Absoluta de Layout Shift (Zero CLS)
- Toda fonte web externa deve possuir regras de fallback métrico com `@font-face` utilizando `ascent-override`, `descent-override` e `size-adjust` sobre fontes de sistema (ex.: Arial), eliminando tremores de layout antes do carregamento da fonte.
- Fontes críticas devem ser pré-carregadas via `<link rel="preload">` no cabeçalho.

## 7. SEO Técnico sem Redundâncias
- O título da página (`<title>`) deve incluir o nome do site (`${title} — ${siteConfig.name}`).
- O título para redes sociais (`og:title`) deve omitir o nome do site, pois plataformas como LinkedIn, Facebook e X já exibem o `og:site_name` separadamente, evitando truncamento aos 60 caracteres.

## 8. Salvaguarda Pós-Build e Princípio do Teste que Falha
- Um build nunca é considerado concluído apenas pelo `exit code 0`. O script `node scripts/verify-build.mjs` deve inspecionar a pasta de saída (`dist/`) procurando páginas renderizadas como strings `[object Object]`, assets binários corrompidos e assinaturas mágicas de imagem.
- **Regra do Teste Confiável:** Uma verificação não está pronta até ter falhado de propósito contra o estado quebrado que ela se propõe a capturar.
