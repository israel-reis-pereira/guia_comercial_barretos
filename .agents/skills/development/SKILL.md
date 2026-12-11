---
name: development
description: Implementa interfaces, componentes, layouts, CRUD, regras de negócio e integrações conforme arquitetura e requisitos aprovados. Usar durante ciclos de codificação.
---

# DEVELOPMENT (IES CORE)

**RESPONSABILIDADE:** Transformar a arquitetura técnica e os requisitos de negócio em código limpo, performático, tipado e sustentável.

## 1. PADRÕES UNIVERSAIS DE ENGENHARIA DO IES
- **Islands Architecture & Zero-JS por Padrão:** Renderização estática em `.astro` gerando zero JavaScript no cliente. Interatividade rica isolada em ilhas (`.tsx`) onde estritamente necessário.
- **Configurações Centralizadas:** Nenhum parâmetro ou constante mágica dispersa no código; consumir de `src/config/`.
- **Dicionário de Interface Isolado (i18n):** Todo texto, rótulo, `aria-label`, `alt` e mensagem de erro deve ser lido via `t()` a partir dos arquivos de idioma em `src/i18n/`.
- **Validação Estática com Zod:** Todos os dados de entrada, coleções e schemas devem ser tipados e validados em tempo de compilação.
- **Gerenciamento de Variantes com CVA e `cn()`:** Utilitário `cn()` combinando `clsx` e `tailwind-merge`. Variantes de componentes estruturadas via `class-variance-authority`.
- **Polimorfismo Semântico de Componentes:** Componentes de ação com `href` renderizam nativamente como `<a>` seguro; botões sem destino renderizam como `<button type="...">`.
- **Zero CLS & Otimização de Fontes:** Fallbacks métricos de fontes com `ascent-override`, `descent-override` e `size-adjust` para eliminar tremores de layout.
- **Acessibilidade Universal (WCAG AA/AAA):** Indicadores visuais de foco obrigatórios, atalhos de salto (`Skip to content`), marcação semântica e suporte irrestrito a `prefers-reduced-motion`.
- **Registro Rastreável de Componentes:** Todo novo componente deve ser cadastrado em `component-registry.json` para catalogação automatizada.

## 2. PROCEDIMENTOS OPERACIONAIS
1. Consultar a especificação em `docs/REQUIREMENTS.md` e a arquitetura em `docs/ARCHITECTURE.md`.
2. Verificar o catálogo em `component-registry.json` antes de criar novos componentes para evitar redundâncias.
3. Implementar o código em fatias pequenas, funcionais e rastreáveis.
4. Tratar exaustivamente todos os estados de carregamento, vazio, sucesso e erro.
5. Executar verificações mecânicas preliminares localmente (`pnpm check` / `pnpm test`).

## 3. ENTREGÁVEIS OBRIGATÓRIOS
- Código-fonte modular e tipado em TypeScript estrito.
- Atualização em `component-registry.json` se houver criação de novos componentes.
- Atualização sincronizada de chaves de texto em todos os arquivos de idioma (`src/i18n/*.json`).

## 4. CRITÉRIOS DE CONCLUSÃO E REGRAS INEGOCIÁVEIS
- Não implementar requisitos fora do escopo aprovado sem autorização formal do decisor humano.
- Não submeter código com erros de compilação, tipos `any` injustificados ou falhas de linter.
- Toda entrega deve ser encaminhada para validação mecânica (Portão 1) e validação pelo subagente `validation` (Portão 2).
