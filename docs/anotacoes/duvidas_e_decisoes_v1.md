# Dúvidas e Decisões Pendentes — Guia Comercial de Barretos (v1)

Registro centralizado conforme `docs\anotacoes\para_tirar_duvidas.md`.

---

## 1. Arquitetura da v1: Estático Puro vs. Backend (D1 + Área Logada)

- **Origem:** `referencias_ia\guia-comercial-barretos-mvp\README.md` e `docs\anotacoes\pesquisa_inicial.md`.
- **Contexto:** Na v1 você precisa colocar o diretório no ar rápido, com custo R$ 0,00, SEO forte e 50+ estabelecimentos de Barretos validados com autorização.
- **Alternativas:**
  1. **Opção A — Astro Estático (JSON/Content Collection + busca local):**
     - *Como funciona:* Os dados curados (via script Python a partir dos CSVs/Dados Abertos + formulários) ficam em `src/data/empresas.json` dentro do repositório. O Astro gera páginas estáticas ultrarrápidas na Cloudflare, sem banco de dados nem login. Formulários externos (solicitação de alteração/inclusão) usam endpoint simples ou `mailto:` / Resend.
     - *Vantagens:* Custo R$ 0,00, zero manutenção de banco/auth, SEO máximo, deploy imediato, sem risco de vazamento de painel admin.
     - *Desvantagens:* Para publicar novos comércios, você atualiza o JSON e faz `git push` (não há painel web logado).
  2. **Opção B — Astro Híbrido + Cloudflare D1 + Área Logada:**
     - *Como funciona:* Banco SQLite na borda (D1), rotas SSR no Worker, autenticação admin, upload de fotos no R2.
     - *Vantagens:* Permite editar empresas direto pelo navegador sem mexer no Git.
     - *Desvantagens:* Exige migrations D1, autenticação segura, proteção contra brute-force/CSRF, controle de limites do plano gratuito e triplica o tempo até a v1 ir ao ar.
- **Recomendação:** **Opção A na v1** (usando exatamente o schema do `modelo-negocios.csv`), evoluindo para D1 na v2 apenas quando o volume de atualizações diárias justificar um painel admin.
- **Decisão pendente:** Aprova iniciar a **v1 com Opção A (Estático + JSON curado + busca/filtros no cliente)**?

---

## 2. Endereço de Publicação: Subpath vs. Subdomínio Dedicado

- **Origem:** Solicitação do usuário (`projetos.israelreispereira.com.br/guia-comercial-barretos/`).
- **Contexto:** Publicar múltiplos repositórios diferentes sob o mesmo subdomínio em subpastas (`/guia-comercial-barretos/`) exige `base: '/guia-comercial-barretos'` no Astro e um Worker roteador na frente para encaminhar cada subpath ao projeto certo. Já um subdomínio dedicado por projeto (ex.: `guiabarretos.israelreispereira.com.br`) aponta direto no DNS/Cloudflare Workers sem roteador intermediário e sem conflito de rotas `/_astro/*`.
- **Recomendação:** Subdomínio dedicado (`guiabarretos.israelreispereira.com.br` ou `guia.israelreispereira.com.br`) se cada projeto tiver seu próprio repositório no GitHub; manter subpath apenas se `projetos.israelreispereira.com.br` for um único monorepo/roteador.
- **Decisão pendente:** Prefere **subdomínio dedicado** (ex.: `guiabarretos.israelreispereira.com.br`) ou **subpath** (`projetos.israelreispereira.com.br/guia-comercial-barretos/`)?

---

## 3. Identidade Visual (IES Studio vs. Protótipo MVP)

- **Origem:** `projeto_em_desenvolvimento\IES_CORE\layers\studio\` vs. `referencias_ia\guia-comercial-barretos-mvp\index.html`.
- **Contexto:** O módulo `IES Studio` do `IES_CORE` traz por padrão o tema escuro do `Astro-Rocket`, enquanto o protótipo escolhido por você (`guia-comercial-barretos-mvp`) usa layout claro, limpo e de alta legibilidade (`#f7f8fa`, `#fff`, acento `#155eef`, fontes `Manrope` + `DM Sans`).
- **Recomendação:** Manter **100% da governança e engenharia do `IES Core`** (Zod, acessibilidade, `verify-build.mjs`, `check-secrets.mjs`, subagente `validation`), mas aplicar a **paleta clara e o layout do `guia-comercial-barretos-mvp`** convertidos em tokens CSS próprios do projeto.
- **Decisão pendente:** Confirma seguir o **visual claro do `guia-comercial-barretos-mvp`** sob a engenharia do `IES Core`?

---

## 4. Pipeline Inicial de Dados (Dados Abertos + `modelo_de_como_copiei_dados_da_empresa.md`)

- **Origem:** `dados_das_empresas\dados_abertos\exemplares_para_leitura.md` e `docs\anotacoes\modelo_de_como_copiei_dados_da_empresa.md`.
- **Contexto:** Podemos criar um script Python local que cruza `ESTABELE` + `EMPRECSV` filtrando apenas município `6209` (Barretos) e situação `02` (Ativa) e/ou converte suas coletas manuais para o formato exato de `modelo-negocios.csv` (validado com Zod antes do build), respeitando a LGPD (apenas dados comerciais públicos/autorizados, sem CPF ou contatos pessoais).
- **Decisão pendente:** Na v1, você quer iniciar com **amostra curada (ex.: 20–50 empresas reais autorizadas + modo demo opcional)** ou já rodar o extrator Python nos CSVs da Receita Federal para gerar a base filtrada de Barretos para revisão?
