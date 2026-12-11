# ARQUITETURA TÉCNICA DO PROJETO

**Projeto:** [Nome do Projeto]  
**Data:** [Data de Criação]  
**Status:** Planejado | Em Desenvolvimento | Produção  

---

## 1. Visão Geral da Arquitetura
[Descrição em alto nível do padrão adotado: ex. Islands Architecture com Astro, React e Tailwind CSS]

```mermaid
graph TD
    Client[Navegador / Cliente] --> CDN[Cloudflare CDN / Edge Cache]
    CDN --> SSG[Páginas Estáticas SSG - Zero JS]
    CDN --> Islands[Ilhas Interativas React / Island Hydration]
    CDN --> API[API Endpoints / Edge Functions]
    API --> DB[(Banco de Dados / Armazenamento)]
```

## 2. Stack Tecnológica Declarada
| Componente | Tecnologia | Versão | Justificativa Técnica |
| :--- | :--- | :--- | :--- |
| Framework Base | Astro | ^5.0 / ^7.0 | Islands architecture, renderização estática por padrão, zero JS inicial |
| Biblioteca de UI | React | ^19.0 | Ilhas ricas e estados reativos isolados |
| Estilização | Tailwind CSS | ^4.0 | Utilitários atômicos modernos com Vite |
| Tipagem & Schemas| TypeScript / Zod | ^5.7 / ^3.24 | Tipagem estática rigorosa e validação em compilação |
| Testes | Vitest | ^3.0 | Testes unitários rápidos compatíveis com Vite |

## 3. Estrutura de Diretórios
```
src/
├── config/          # Configurações centrais do site (branding, menus, i18n, consent)
├── content/         # Coleções de dados e conteúdo (validadas por Zod)
├── i18n/            # Dicionários de interface sem hardcode
├── components/      # Componentes de interface catalogados em component-registry.json
├── layouts/         # Estruturas de casca (BaseLayout, PageLayout)
├── lib/             # Helpers, utilitários (cn.ts) e lógica compartilhada
├── styles/          # Tokens de design e temas CSS
└── pages/           # Rotas da aplicação
```

## 4. Modelo de Dados e Schemas Zod
[Descrever as entidades centrais, atributos e schemas Zod que garantem a tipagem de conteúdo]

## 5. Registro de Decisões de Arquitetura (ADR)
> **Fonte Única de Verdade:** Todas as decisões arquiteturais estruturantes deste projeto são registradas formalmente no arquivo central [DECISIONS.md](../DECISIONS.md) na raiz do repositório, em conformidade com as diretrizes de governança do IES Core.
