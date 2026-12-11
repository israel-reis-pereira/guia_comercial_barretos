# DIRETRIZES DE ACESSIBILIDADE UNIVERSAL (IES CORE)

Todo projeto gerido pelo **Israel Engineering System (IES)** deve cumprir com rigor as diretrizes de acessibilidade WCAG 2.2 níveis AA e AAA:

## 1. Foco Visível Obrigatório
- Todos os elementos interativos (botões, links, campos de formulário, abas, modais) devem ter anéis de foco visíveis (`outline` ou `ring`) com contraste mínimo de 3:1 contra o fundo.
- Nunca desativar o outline de foco (`outline: none`) sem fornecer uma substituição visualmente explícita e de alto contraste.

## 2. Salto para o Conteúdo Principal (`Skip to Content`)
- Toda página deve incluir um atalho "Pular para o conteúdo principal" no topo da estrutura HTML (`<a href="#main-content" class="sr-only focus:not-sr-only ...">`).
- O elemento `<main>` deve possuir `id="main-content"` e `tabindex="-1"` para receber foco programático quando acionado.

## 3. Respeito ao Usuário e Movimento Reduzido
- Qualquer transição, animação CSS ou efeito de scroll-reveal deve respeitar obrigatoriamente a media query `prefers-reduced-motion: reduce`.
- Para usuários com preferência de movimento reduzido, todas as transições e transformações geométricas devem ser neutralizadas (`animation: none !important; transition: none !important; transform: none !important;`).

## 4. Semântica HTML e Links
- Componentes de navegação ou botões com atributo `href` devem ser renderizados semanticamente como elementos `<a>`.
- Botões que disparam ações programáticas ou abrem diálogos devem ser renderizados semanticamente como elementos `<button type="button">`.
- Estados desabilitados de navegação (ex.: página anterior quando já se está na página 1) devem ser renderizados como `<span>` com `aria-hidden="true"`, em vez de tags `<a>` sem `href`.

## 5. Leitores de Tela e Rótulos Textuais
- Todo ícone visual interativo desacompanhado de texto visível deve possuir atributo `aria-label` descritivo ou elemento `<span class="sr-only">`.
- Imagens informativas devem possuir atributo `alt` claro e conciso; imagens puramente decorativas devem receber `alt=""` e `aria-hidden="true"`.
- Modais e gavetas devem implementar armadilha de foco (*focus trap*), fechar ao pressionar a tecla `Escape` e restaurar o foco para o elemento disparador ao serem encerrados.
