# Auditoria tecnológica — plataforma local de Barretos-SP

**Diagnóstico: a stack atual é parcialmente adequada — e é uma boa base para o MVP.** Astro + Cloudflare Workers + D1 + R2 é leve, barato e adequado para um diretório local mantido por uma pessoa; o principal ajuste recomendado é usar **Astro estático/híbrido + uma API mínima**, e não transformar todo o site em aplicação server-renderizada desde o início.

A combinação não é inadequada, mas exige disciplina arquitetural: D1 é SQLite serverless, não um Postgres completo; R2 é objeto storage, não CDN de imagens por si só; e o Workers Free tem limites diários relevantes. [developers.cloudflare](https://developers.cloudflare.com/workers/platform/pricing/)

## Avaliação da stack atual

| Componente | Veredito | Justificativa |
|---|---|---|
| Astro | **Adequado** | Excelente para páginas públicas, SEO, conteúdo e carregamento rápido; permite renderizar a maior parte do catálogo estaticamente e usar ilhas de JavaScript apenas onde houver interação. O adaptador oficial suporta rotas sob demanda, Actions e sessões no Cloudflare.  [docs.astro](https://docs.astro.build/pt-br/guides/integrations-guide/cloudflare/) |
| Cloudflare Workers | **Adequado, com limites** | Boa opção para API, formulários, autenticação e integrações. No plano gratuito há 100 mil requisições/dia, 10 ms de CPU por requisição, 128 MB de memória e até 50 subrequests por invocação.  [cloudflare](https://www.cloudflare.com/plans.md) |
| Cloudflare D1 | **Adequado para MVP** | Banco SQL serverless, simples de operar e integrado ao Workers. Porém, o plano gratuito limita cada banco a 500 MB, a conta a 5 GB e permite 5 milhões de leituras e 100 mil escritas por dia; ao atingir os limites diários, as consultas param.  [developers.cloudflare](https://developers.cloudflare.com/d1/platform/limits/) |
| Cloudflare R2 | **Adequado** | Bom para fotos de estabelecimentos, logos e arquivos. O plano gratuito inclui 10 GB-mês de armazenamento, 1 milhão de operações Classe A e 10 milhões Classe B por mês; egress para internet é gratuito.  [developers.cloudflare](https://developers.cloudflare.com/workers/platform/pricing/) |
| PWA | **Adequado** | Service worker habilita cache offline e Push API; a experiência deve ser progressiva, não exigir instalação para o uso básico.  [web](https://web.dev/learn/pwa/service-workers) |
| Registro.br | **Adequado** | Domínio `.com.br` é apropriado para uma plataforma municipal brasileira; o ponto crítico é DNS, certificado e e-mail transacional, não o registrador. |

## O que precisa mudar

Não recomendo trocar a base agora. Recomendo **manter Astro, Workers, D1 e R2**, mas estruturar o projeto assim:

- **Catálogo público**: páginas Astro majoritariamente estáticas ou com renderização híbrida, para SEO e desempenho.
- **API**: Workers apenas para ações dinâmicas — busca, formulário do comerciante, painel administrativo, autenticação e notificações.
- **Banco**: D1 como fonte de verdade estruturada, com migrations versionadas e backup exportado periodicamente.
- **Imagens**: R2 + transformações/entrega otimizada; nunca servir fotos originais grandes diretamente.
- **Busca inicial**: SQL com índices, `LIKE` controlado e normalização de texto; sem Elasticsearch, Algolia ou busca vetorial no MVP.
- **Mapas**: mapa embarcado apenas na página do estabelecimento e em filtros simples; geolocalização é opcional e deve pedir permissão explicitamente. [web](https://web.dev/learn/pwa/architecture)
- **PWA**: instalável, mas o conteúdo principal deve funcionar sem instalação e sem login.

O erro mais comum seria usar Workers/D1 para renderizar dinamicamente todas as páginas do diretório. Isso aumenta consumo de requisições e leituras de banco, complica SEO e cria dependência desnecessária do backend para conteúdo que muda pouco.

## Alternativas relevantes

| Opção | Ganho principal | Custo/complexidade | Decisão para este projeto |
|---|---|---|---|
| **Astro + Cloudflare (atual)** | Site rápido, SEO forte, custo baixo, um único ecossistema | Baixa a média; requer conhecer Workers, D1 e R2 | **Manter** |
| Next.js + Vercel/Supabase | Ecossistema React muito maduro; Server Actions e Server Components facilitam formulários e mutações | Média; mais conceitos de React, cache e deploy | Não é necessário no MVP |
| Remix/React Router + banco externo | Boa modelagem de formulários e web standards | Média | Não recomendado agora |
| WordPress + plugins | Publicação e painel quase prontos | Baixa para conteúdo, porém alta para customização, segurança e performance | Não recomendado como núcleo |
| Firebase | Auth, banco e push integrados | Baixa inicial, forte lock-in e custos podem crescer | Não recomendado como base principal |
| Supabase + Astro | Postgres real, Auth, RLS e APIs | Baixa a média; adiciona um fornecedor | Alternativa sólida se o produto evoluir para contas, permissões e dados relacionais complexos |

O Next.js é competente, mas não resolve um problema que a stack atual não resolva. Suas Server Actions são voltadas a mutações e formulários, com verificações de segurança no servidor, porém introduzem mais superfície de aprendizado em React, cache e renderização. [nextjs](https://nextjs.org/docs/app/guides/server-actions)

O Supabase é uma alternativa forte quando o sistema precisar de autenticação sofisticada, permissões por papel e Postgres avançado. Seu plano gratuito inclui banco Postgres dedicado de 500 MB e Row Level Security integrada ao Auth; o plano Pro começa em US$ 25/mês.  Para um diretório local, D1 já cobre o MVP com menor número de serviços. [supabase](https://supabase.com/pricing)

## Stack recomendada

**Mantenha a stack atual, com uma arquitetura mais simples e orientada a conteúdo.**

- **Frontend:** Astro, com páginas estáticas para listagens, categorias e fichas de estabelecimento.
- **Backend:** Cloudflare Workers para API e Server Actions do Astro.
- **Banco:** Cloudflare D1, com schema relacional simples.
- **Arquivos:** Cloudflare R2 para imagens e documentos.
- **Domínio/DNS/CDN:** Cloudflare.
- **Autenticação:** inicialmente painel próprio com senha forte, rate limit e sessão; depois, se necessário, provedor externo.
- **Notificações:** Web Push nativo, mediante consentimento.
- **Mapas:** Mapa estático ou Leaflet + tiles gratuitos no MVP; Google Maps apenas se houver necessidade comprovada.
- **E-mail transacional:** serviço externo dedicado, com domínio próprio e SPF/DKIM/DMARC.

Essa escolha prioriza um único desenvolvedor, baixo custo, SEO local e possibilidade de migração futura sem reescrever todo o produto.

## Arquitetura proposta

```text
Usuário / PWA
   |
   | HTTPS
   v
Cloudflare CDN + DNS + WAF básico
   |
   +---------------------------+
   |                           |
   v                           v
Astro — páginas públicas      Cloudflare Worker — API
(catálogo, categorias, SEO)   (busca, formulários, admin)
   |                           |
   |                           +--> Cloudflare D1
   |                           |      (estabelecimentos,
   |                           |       produtos, serviços,
   |                           |       eventos, usuários)
   |                           |
   |                           +--> Cloudflare R2
   |                                  (fotos, logos, documentos)
   |
   +--> Service Worker / Cache
        (PWA offline, push)
```

### Modelo de dados inicial

- `establishments`: id, nome, slug, categoria, descrição, endereço, bairro, telefone, WhatsApp, site, horários, status, verificado, coordenadas.
- `categories`: id, nome, slug, ícone.
- `products_services`: id, establishment_id, título, descrição, preço opcional, categoria, status.
- `events`: id, título, descrição, local, data/hora, link, status.
- `jobs`: id, título, empresa, descrição, contato, data de publicação, status.
- `correction_requests`: id, establishment_id, campo, valor sugerido, contato, status.
- `admin_users`: id, e-mail, hash de senha, papel, criado_em.
- `push_subscriptions`: id, endpoint, chaves criptográficas, consentimento, criado_em.

Evite criar tabelas de “avaliações”, “mensagens”, “chat”, “pagamentos” ou “usuários finais” no MVP. Elas aumentam risco de LGPD, moderação e suporte sem gerar valor imediato.

## Custos e limites gratuitos

Com base nos limites oficiais atuais:

| Serviço | Cota gratuita | Limite crítico |
|---|---:|---|
| Cloudflare Workers Free | 100 mil requisições/dia | 10 ms de CPU por requisição; 50 subrequests por invocação.  [cloudflare](https://www.cloudflare.com/plans.md) |
| Cloudflare D1 Free | 5 GB totais; 10 bancos | 500 MB por banco; 5 milhões de linhas lidas e 100 mil escritas por dia.  [cloudflare](https://www.cloudflare.com/plans.md) |
| Cloudflare R2 Free | 10 GB-mês | 1 milhão de operações Classe A e 10 milhões Classe B por mês.  [developers.cloudflare](https://developers.cloudflare.com/workers/platform/pricing/) |
| Astro | Open source | Custo de build/hospedagem depende da plataforma; no Cloudflare, o custo principal é o uso de Workers. |
| Domínio `.com.br` | Pago | Renovação anual e eventualmente e-mail profissional. |

**Estimativa prática:** o MVP pode operar sem custo de infraestrutura enquanto o tráfego for moderado. O primeiro custo relevante tende a ser domínio, e-mail transacional e, se necessário, o plano pago do Cloudflare quando os limites diários forem atingidos. Não assuma que “gratuito” significa “ilimitado”: D1 bloqueia consultas quando o limite diário é alcançado. [developers.cloudflare](https://developers.cloudflare.com/d1/platform/pricing/)

## Riscos técnicos

- **Busca mal planejada:** não comece com busca por produto em tempo real em todo o banco. Indexe títulos, categorias, bairro e descrição; use paginação e filtros.
- **D1 como único ponto crítico:** implemente migrations, exportações regulares e um procedimento de restauração testado.
- **Imagens pesadas:** exija compressão no upload, gere versões otimizadas e sirva imagens responsivas.
- **Conteúdo desatualizado:** o formulário de correção é essencial, mas precisa de moderação; não permita edição pública direta.
- **Push sem valor:** notificações genéricas geram desinstalação. Peça permissão após uma ação clara, como “acompanhar eventos” ou “receber novidades da categoria”.
- **LGPD:** colete o mínimo necessário; separe dados de contato comercial de dados pessoais; registre finalidade, retenção e forma de exclusão.
- **Lock-in Cloudflare:** mitigável, mas real. Mantenha SQL padrão, lógica de negócio isolada do runtime e exporte backups fora da plataforma.
- **PWA no iOS:** Push e recursos offline têm diferenças de comportamento entre navegadores e sistemas; nunca trate o PWA como substituto total de um aplicativo nativo. A MDN documenta que Service Workers e Push API sustentam offline e mensagens push, mas permissões e suporte variam por contexto. [developer.mozilla](https://developer.mozilla.org/pt-BR/docs/Web/Progressive_web_apps)

## Estratégia de PWA

1. Torne o site funcional como web comum, indexável e acessível.
2. Adicione `manifest.webmanifest`, ícones, tema, nome e URLs canônicas.
3. Implemente um service worker com estratégias simples:
   - *Cache-first* para fontes, ícones e assets imutáveis.
   - *Network-first* para páginas de listagem e detalhe.
   - Fallback offline para navegação.
4. Não cacheie páginas administrativas nem respostas autenticadas.
5. Implemente Web Push somente com consentimento explícito, endpoint próprio no Worker e possibilidade fácil de cancelamento.
6. Teste instalação, offline, atualização do service worker e notificações em Android e iOS.

Um service worker atua como camada intermediária entre a PWA e os servidores, permitindo offline, sincronização em segundo plano e push. [web](https://web.dev/learn/pwa/service-workers)

## Plano de evolução

### MVP — 4 a 8 semanas

- Cadastro e verificação manual de estabelecimentos.
- Dez categorias.
- Páginas de listagem, categoria e detalhe.
- Busca por nome, categoria, bairro e palavra-chave.
- Filtros básicos.
- Formulário de correção/sugestão.
- Painel administrativo simples.
- SEO técnico: sitemap, metadados, dados estruturados `LocalBusiness`, URLs limpas.
- PWA básica e imagens otimizadas.
- Backup automatizado do D1 e exportação de dados.

### Segunda fase

- Contas para comerciantes, com aprovação e edição limitada.
- Eventos e agenda comunitária.
- Vagas de emprego.
- Informações úteis da cidade.
- Notificações por categoria ou bairro.
- Busca mais robusta, com indexação dedicada somente se o volume justificar.
- Relatórios de visualizações e cliques.
- Moderação, auditoria e controle de versões de conteúdo.

### Expansão

- Planos para anunciantes e destaques pagos.
- Avaliações moderadas.
- Reservas, pedidos ou integração com comércios.
- Aplicativo nativo apenas se push, offline avançado ou recursos do dispositivo forem indispensáveis.
- Migração ou complementação com Postgres/Supabase se surgirem permissões complexas, relacionamentos intensos e necessidade de transações mais sofisticadas.

## O que não implementar agora

- Busca vetorial, IA generativa ou recomendações personalizadas.
- Chat entre usuários e comerciantes.
- Pagamentos dentro da plataforma.
- App nativo Android/iOS.
- Microservices.
- Kubernetes, filas complexas ou arquitetura orientada a eventos.
- Firebase, Supabase, Algolia, Elasticsearch ou Redis como serviços adicionais.
- Login obrigatório para consultar estabelecimentos.
- Geolocalização contínua em segundo plano.

## Decisão técnica

**Mantenha Astro + Cloudflare Workers + D1 + R2 como fundação do MVP.** A mudança necessária não é de fornecedor, mas de arquitetura: use Astro para publicar um catálogo rápido, estático e indexável; use Workers apenas para o que é realmente dinâmico; e trate D1/R2 como recursos com cotas, não como infraestrutura ilimitada. [developers.cloudflare](https://developers.cloudflare.com/workers/platform/pricing/)

Essa é a alternativa tecnicamente mais adequada ao problema real: uma plataforma local, de baixo orçamento, mantida por uma pessoa, com necessidade inicial de descoberta, SEO, conteúdo confiável e crescimento gradual — não uma aplicação complexa em tempo real.

## Documentação oficial

- Astro + Cloudflare: [https://docs.astro.build/pt-br/guides/integrations-guide/cloudflare/](https://docs.astro.build/pt-br/guides/integrations-guide/cloudflare/) [docs.astro](https://docs.astro.build/pt-br/guides/integrations-guide/cloudflare/)
- Astro no Cloudflare Workers: [https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/](https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/) [developers.cloudflare](https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/)
- Preços e limites do Workers: [https://developers.cloudflare.com/workers/platform/pricing/](https://developers.cloudflare.com/workers/platform/pricing/) e [https://developers.cloudflare.com/workers/platform/limits/](https://developers.cloudflare.com/workers/platform/limits/) [developers.cloudflare](https://developers.cloudflare.com/workers/platform/pricing/)
- D1 — limites e preços: [https://developers.cloudflare.com/d1/platform/limits/](https://developers.cloudflare.com/d1/platform/limits/) e [https://developers.cloudflare.com/d1/platform/pricing/](https://developers.cloudflare.com/d1/platform/pricing/) [developers.cloudflare](https://developers.cloudflare.com/d1/platform/limits/)
- R2 — preços: [https://www.cloudflare.com/plans/](https://www.cloudflare.com/plans/) [cloudflare](https://www.cloudflare.com/plans/)
- PWA — MDN: [https://developer.mozilla.org/pt-BR/docs/Web/Progressive_web_apps](https://developer.mozilla.org/pt-BR/docs/Web/Progressive_web_apps) [developer.mozilla](https://developer.mozilla.org/pt-BR/docs/Web/Progressive_web_apps)
- PWA — offline e push: [https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation) [developer.mozilla](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation)
- Service Workers — web.dev: [https://web.dev/learn/pwa/service-workers/](https://web.dev/learn/pwa/service-workers/) [web](https://web.dev/learn/pwa/service-workers)
- Next.js — Server Actions: [https://nextjs.org/docs/app/guides/server-actions](https://nextjs.org/docs/app/guides/server-actions) [nextjs](https://nextjs.org/docs/app/guides/server-actions)
- Supabase — preços e banco: [https://supabase.com/pricing](https://supabase.com/pricing) e [https://supabase.com/database](https://supabase.com/database) [supabase](https://supabase.com/pricing)