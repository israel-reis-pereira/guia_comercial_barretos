# Proposta de arquitetura — Guia Comercial de Barretos-SP

A arquitetura recomendada é **Astro + Cloudflare Workers + D1 + R2 + Zod**, com um painel administrativo de uso exclusivo e um fluxo de correções sempre mediado por aprovação manual. Essa combinação é adequada para um produto público, de baixo custo, mantido por uma pessoa, porque separa conteúdo público, dados administrativos e armazenamento de arquivos, sem exigir servidores tradicionais. [docs.astro](https://docs.astro.build/pt-br/guides/integrations-guide/cloudflare/)

## Decisão de stack

| Camada | Escolha | Justificativa |
|---|---|---|
| Front-end | Astro | Gera páginas rápidas e leves; permite páginas estáticas para conteúdo público e rotas renderizadas sob demanda para busca, formulários e painel.  [docs.astro](https://docs.astro.build/pt-br/guides/integrations-guide/cloudflare/) |
| Backend | Cloudflare Workers | Executa APIs, autenticação, validações e integrações sem servidor dedicado.  [developers.cloudflare](https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/) |
| Banco de dados | Cloudflare D1 | Banco SQL serverless adequado para empresas, categorias, bairros, eventos, correções e auditoria.  [developers.cloudflare](https://developers.cloudflare.com/workers/platform/pricing/) |
| Arquivos | Cloudflare R2 | Guarda CSVs importados, exportações e eventuais imagens, com egress gratuito.  [developers.cloudflare](https://developers.cloudflare.com/workers/platform/pricing/) |
| Validação | Zod | Define schemas TypeScript para CSV, formulários, APIs e regras de negócio.  [v3.zod](https://v3.zod.dev/) |
| Anti-spam | Cloudflare Turnstile | Protege o formulário público de correções; o plano gratuito é indicado para projetos pessoais e pequenos negócios.  [developers.cloudflare](https://developers.cloudflare.com/turnstile/plans/) |
| Agendamento | Cloudflare Cron Triggers | Executa verificações periódicas, como relatórios e monitoramento leve.  [developers.cloudflare](https://developers.cloudflare.com/workers/configuration/cron-triggers/) |

**Ressalva importante:** o D1 no plano gratuito tem limite de 5 GB por conta e 500 MB por banco; para um guia municipal, isso tende a ser folgado, mas imagens e anexos não devem ficar no banco.  O Workers Free também limita requisições a 100 mil por dia e permite até 5 Cron Triggers por conta. [developers.cloudflare](https://developers.cloudflare.com/workers/platform/limits/)

## Arquitetura mínima

```text
Visitante
   |
   v
Astro (páginas públicas)
   |
   +--> API Workers / Server Actions
             |
             +--> D1: empresas, categorias, bairros, eventos, correções, auditoria
             +--> R2: arquivos CSV, exportações, mídia futura
             +--> Turnstile: proteção do formulário público
             +--> Notificações: e-mail simples para o administrador

Administrador
   |
   v
Área privada /admin
   |
   +--> Autenticação forte
   +--> Importação CSV -> validação -> prévia -> aprovação -> publicação
   +--> CRUD de empresas, categorias, bairros e eventos
   +--> Fila de correções
   +--> Histórico e exportações
```

A separação essencial é:

- **Tabelas públicas:** somente dados já aprovados e publicados.
- **Tabelas administrativas:** rascunhos, lotes de importação, correções pendentes e auditoria.
- **R2:** arquivos brutos e exportações, nunca acessíveis publicamente por padrão.
- **Painel:** protegido por autenticação e autorização; nenhum visitante pode criar, editar ou publicar conteúdo.

## Organização de páginas

### Área pública

| Rota | Função |
|---|---|
| `/` | Home com busca, destaques, categorias e eventos |
| `/buscar` | Busca por estabelecimento, produto ou serviço |
| `/categoria/[slug]` | Listagem filtrada por categoria |
| `/bairro/[slug]` | Listagem filtrada por bairro |
| `/empresa/[slug]` | Página individual do estabelecimento |
| `/eventos` | Agenda e informações úteis |
| `/corrigir` | Formulário público de solicitação de correção |
| `/sobre` | Política de privacidade, LGPD, contato e regras de uso |
| `/manifest.webmanifest` | Configuração do PWA instalável |

A página da empresa deve conter: nome, categoria, descrição curta, endereço, bairro, telefone, WhatsApp opcional, site, redes sociais, horários, mapa opcional e botão “Informar correção”.

### Painel administrativo

| Rota | Função |
|---|---|
| `/admin/login` | Login exclusivo do administrador |
| `/admin` | Painel inicial: pendências, qualidade e atividade recente |
| `/admin/empresas` | Lista, busca, edição, desativação e exclusão lógica |
| `/admin/empresas/nova` | Cadastro manual |
| `/admin/importacao` | Upload, validação e prévia de CSV |
| `/admin/importacao/[id]` | Revisão linha a linha e confirmação de publicação |
| `/admin/correcoes` | Fila de solicitações públicas |
| `/admin/correcoes/[id]` | Comparação antes/depois, aprovação ou rejeição |
| `/admin/categorias` | Gestão de categorias e sinônimos |
| `/admin/bairros` | Gestão de bairros |
| `/admin/eventos` | Gestão de eventos e avisos |
| `/admin/relatorios` | Qualidade de dados, duplicidades e links quebrados |
| `/admin/auditoria` | Histórico de alterações e ações administrativas |
| `/admin/exportacoes` | Geração e download de CSV/XLSX |

## Módulos e componentes

- **Busca:** indexação simples por nome, categoria, bairro, produtos e serviços; comece com SQL `LIKE`/FTS e evite Elasticsearch ou Algolia.
- **Catálogo:** empresas, categorias, bairros, horários, contatos, eventos e tags.
- **Importação:** parser de CSV, normalização, detecção de duplicidade, staging e publicação controlada.
- **Correções:** formulário público, fila de moderação, comparação de campos e aplicação manual.
- **Auditoria:** registro de quem fez o quê, quando e qual era o valor anterior.
- **PWA:** manifest, ícones, service worker leve e cache de páginas públicas; não cacheie painel ou APIs administrativas.
- **Notificações:** e-mail para novas correções e resultados de importação; comece com um único destinatário: você.

## Modelo inicial de dados

```text
empresa
- id
- slug
- nome
- nome_fantasia
- descricao
- categoria_id
- bairro_id
- endereco
- numero
- complemento
- cep
- latitude / longitude
- telefone_principal
- whatsapp
- site
- instagram / facebook
- horarios (JSON)
- produtos_servicos (texto ou tabela separada)
- status: ativo | inativo | pendente | arquivado
- publicado_em
- atualizado_em
- fonte_cadastro: manual | importacao_csv
- hash_conteudo

categoria
- id, slug, nome, categoria_pai_id, ativo

bairro
- id, slug, nome, ativo

evento
- id, titulo, descricao, data_inicio, data_fim, local, empresa_id, status

importacao_lote
- id, arquivo_r2_key, total_linhas, status, criado_em, concluido_em

importacao_registro
- id, lote_id, linha, payload_normalizado, status, erros, empresa_id
- status: novo | atualizacao | duplicado | erro | aprovado | rejeitado

correcao
- id, empresa_id, campo, valor_atual, valor_sugerido, justificativa
- contato_opcional, status, ip_hash, user_agent_hash, criado_em, analisado_em

auditoria
- id, entidade, entidade_id, acao, dados_antes, dados_depois, admin_id, criado_em

sessao_admin
- id, admin_id, token_hash, expira_em, criado_em, revogado_em
```

Use **exclusão lógica** (`status = arquivado`) em vez de apagar empresas, preservando histórico e permitindo restauração.

## Fluxo de importação CSV

A regra central é: **importar nunca publica automaticamente**.

1. O administrador envia um arquivo CSV no painel.
2. O arquivo é validado por extensão, MIME, tamanho, delimitador, codificação e cabeçalhos obrigatórios.
3. O original é armazenado no R2, em bucket privado, com nome versionado.
4. O sistema processa o arquivo em lotes, sem travar a interface.
5. Zod valida cada linha: campos obrigatórios, tamanho, formato de telefone, URL, e-mail, coordenadas e categorias.
6. O sistema normaliza telefone, endereço, nome, bairro e categoria.
7. O sistema identifica possíveis duplicidades por CNPJ quando disponível, telefone normalizado, endereço normalizado e similaridade de nome.
8. Cada linha recebe uma classificação: **novo**, **atualização**, **duplicado** ou **erro**.
9. O administrador visualiza uma prévia comparativa e corrige conflitos.
10. Somente após confirmação explícita os registros selecionados são gravados na tabela pública.
11. O lote, as decisões e os erros ficam registrados para auditoria.

### Normalizações recomendadas

- Telefone: remover caracteres não numéricos, padronizar DDD e formato de exibição.
- Endereço: trim, capitalização controlada, remoção de espaços duplicados e padronização de abreviações comuns.
- Categoria: mapear sinônimos para uma categoria canônica, por exemplo “Pet Shop”, “Petshop” e “Pet shop”.
- Bairro: usar tabela oficial de bairros, com apelidos aceitos.
- Nome: trim, colapso de espaços e comparação sem acentos/maiúsculas para duplicidade.
- URL: exigir `https://` ou normalizar para ele.

## Fluxo de correções

### Fluxo público

1. O visitante abre `/empresa/[slug]` e clica em “Informar correção”.
2. O formulário é protegido por Turnstile e solicita apenas campos necessários.
3. O usuário indica o campo, propõe o valor correto e, opcionalmente, explica a alteração.
4. O sistema cria uma `correcao` com status `pendente`; nada é alterado no cadastro público.
5. O administrador recebe uma notificação por e-mail.

### Fluxo administrativo

1. No painel, o administrador abre a correção.
2. O sistema exibe valor atual, valor sugerido, justificativa e página da empresa.
3. O administrador pode aprovar, editar antes de aprovar, rejeitar ou solicitar mais informações.
4. Ao aprovar, o sistema grava o novo valor, cria registro de auditoria e marca a correção como `aplicada`.
5. Ao rejeitar, registra motivo e mantém o histórico.

## Google Forms x formulário próprio

| Critério | Google Forms | Formulário próprio |
|---|---|---|
| Tempo de criação | Muito rápido | Maior no início |
| Custo | Gratuito | Incluído na plataforma |
| Anti-spam | Recursos básicos do Google | Turnstile, rate limit e validação Zod |
| Integração com painel | Exige sincronização via Sheets/Apps Script ou importação manual | Registro nativo na fila de moderação |
| Experiência do comerciante | Familiar, mas sai do site | Permanece no site, com contexto do estabelecimento |
| Controle de dados e LGPD | Dados ficam no ecossistema Google | Dados ficam no seu D1/R2 |
| Manutenção | Menor | Moderada |
| Auditoria e rastreabilidade | Limitada | Completa |

**Recomendação:** use **formulário próprio como solução principal**, porque ele cria automaticamente o registro pendente, preserva o contexto da empresa e mantém o fluxo dentro da sua plataforma. O Google Forms pode ser mantido como **canal de contingência** durante os primeiros meses, com revisão manual e importação posterior; o Google Forms pode vincular respostas a uma planilha e o Apps Script permite ler respostas programaticamente. [developers.google](https://developers.google.com/apps-script/reference/forms)

Não recomendo integrar Google Forms automaticamente ao banco logo no início: isso cria uma dependência externa, um segundo ponto de falha e risco de duplicação de registros.

## Automações recomendadas

Implemente apenas automações que reduzam trabalho repetitivo e não decidam sozinhas sobre publicação.

| Automação | Ferramenta | Periodicidade | Decisão |
|---|---|---|---|
| Validação e normalização de CSV | Zod + Worker | No upload | Automática, mas publicação é manual |
| Detecção de duplicidades | SQL + regras de similaridade | No upload | Sugestão; administrador decide |
| Notificação de novas correções | Worker + e-mail | Imediata | Automática |
| Relatório de qualidade | Cron Trigger + D1 | Semanal | Automática |
| Detecção de cadastros antigos | Cron Trigger + D1 | Mensal | Sugestão de revisão |
| Verificação de links | Cron Trigger + Worker | Mensal | Sugestão de revisão |
| Backup lógico do D1 | Exportação/backup para R2 | Semanal | Automática |
| Exportação de cadastros | Worker + R2 | Sob demanda | Manual |

**Não recomende inicialmente:** IA para cadastrar empresas, web scraping automático, atualização automática de dados, respostas automáticas a comerciantes ou publicação automática de correções. Esses recursos aumentam custo, risco jurídico e necessidade de supervisão.

O Cloudflare Workers permite Cron Triggers com handler `scheduled()`; no plano gratuito há limite de 5 Cron Triggers por conta, CPU de 10 ms por execução e duração máxima de 15 minutos por trigger.  Portanto, use poucos agendamentos, executando tarefas pequenas e idempotentes. [developers.cloudflare](https://developers.cloudflare.com/workers/configuration/cron-triggers/)

## Custos e limites gratuitos

| Serviço | Cota gratuita relevante | Implicação prática |
|---|---|---|
| Cloudflare Workers Free | 100 mil requisições/dia; 5 Cron Triggers por conta | Suficiente para um guia municipal inicial.  [developers.cloudflare](https://developers.cloudflare.com/workers/platform/limits/) |
| D1 Free | 5 GB totais por conta; 500 MB por banco; 5 milhões de leituras/dia; 100 mil gravações/dia | Adequado para milhares de empresas e correções; evite armazenar imagens no banco.  [cloudflare](https://www.cloudflare.com/plans.md) |
| R2 Free | 10 GB-mês de armazenamento; 1 milhão de operações Classe A/mês; 10 milhões Classe B/mês; egress gratuito | Bom para CSVs, exportações e imagens iniciais.  [cloudflare](https://www.cloudflare.com/plans.md) |
| Turnstile Free | Gratuito; até 20 widgets no plano gratuito | Protege o formulário público sem custo.  [developers.cloudflare](https://developers.cloudflare.com/turnstile/plans/) |
| Google Forms | Gratuito | Útil como contingência, mas exige revisão manual ou integração posterior.  [support.google](https://support.google.com/docs/answer/6281888?hl=pt-BRArquivado) |

Para um projeto de baixo orçamento, a meta deve ser operar inicialmente dentro do plano gratuito, com domínio próprio e backups externos como únicos custos possivelmente necessários.

## Estrutura de diretórios

```text
guia-barretos/
├── src/
│   ├── pages/
│   │   ├── index.astro
│   │   ├── buscar.astro
│   │   ├── categoria/[slug].astro
│   │   ├── bairro/[slug].astro
│   │   ├── empresa/[slug].astro
│   │   ├── eventos.astro
│   │   ├── corrigir.astro
│   │   └── admin/
│   │       ├── login.astro
│   │       ├── empresas/
│   │       ├── importacao/
│   │       ├── correcoes/
│   │       ├── relatorios/
│   │       └── auditoria.astro
│   ├── components/
│   │   ├── SearchBar.astro
│   │   ├── BusinessCard.astro
│   │   ├── FilterPanel.astro
│   │   ├── BusinessContact.astro
│   │   ├── CorrectionForm.astro
│   │   └── admin/
│   ├── layouts/
│   │   ├── PublicLayout.astro
│   │   └── AdminLayout.astro
│   ├── lib/
│   │   ├── db.ts
│   │   ├── auth.ts
│   │   ├── csv.ts
│   │   ├── normalize.ts
│   │   ├── dedupe.ts
│   │   ├── audit.ts
│   │   └── notifications.ts
│   ├── schemas/
│   │   ├── empresa.ts
│   │   ├── importacao.ts
│   │   └── correcao.ts
│   └── styles/
├── public/
│   ├── icons/
│   └── manifest.webmanifest
├── functions/ ou api/  # conforme estratégia de rotas do Astro/Workers
├── migrations/
│   ├── 0001_init.sql
│   └── 0002_correcoes.sql
├── scripts/
│   ├── seed-categorias.ts
│   └── backup-d1.ts
└── wrangler.toml
```

## Segurança e governança

- **Autenticação:** senha forte, rate limit no login, sessões com token aleatório, expiração, revogação e cookies `HttpOnly`, `Secure` e `SameSite=Lax`.
- **Autorização:** todas as rotas `/admin/*` exigem sessão válida; não use “área oculta” como segurança.
- **Upload CSV:** limite de tamanho, verificação de tipo real, cabeçalhos obrigatórios, limite de linhas, processamento em chunks e quarentena do arquivo original.
- **Validação:** Zod em todas as entradas — CSV, formulário público, APIs e painel. Zod é uma biblioteca de validação baseada em schemas, com inferência de tipos TypeScript. [v3.zod](https://v3.zod.dev/)
- **Anti-spam:** Turnstile, rate limit por IP, honeypot e limite de envios por período.
- **Privacidade:** não peça CPF, documentos ou dados sensíveis; trate nome, e-mail e telefone de contato como dados pessoais e informe finalidade, retenção e direitos do titular.
- **Auditoria:** registre criação, edição, publicação, desativação, importação, aprovação e rejeição.
- **Backups:** exportação periódica do D1 para R2 e, idealmente, uma cópia externa periódica; R2 não substitui uma estratégia de recuperação de desastre.
- **Separação de dados:** buckets R2 privados, credenciais apenas em segredos do Workers, sem chaves no front-end e sem exposição de tabelas administrativas por API pública.

## Plano de implementação

### Etapa 1 — Fundação

- Criar projeto Astro, configurar adaptador Cloudflare, D1, R2, Zod e repositório Git.
- Modelar banco inicial e criar migrações.
- Implementar layout responsivo, home, busca básica e página de empresa.
- Publicar PWA mínimo.

### Etapa 2 — Administração essencial

- Implementar login seguro e proteção do painel.
- Criar CRUD de empresas, categorias e bairros.
- Implementar auditoria e exclusão lógica.
- Adicionar exportação CSV.

### Etapa 3 — Importação controlada

- Implementar upload para R2, parser de CSV, validação Zod e normalização.
- Criar staging, prévia, detecção de duplicidades e confirmação manual.
- Registrar lote, erros e decisões.

### Etapa 4 — Correções públicas

- Criar formulário próprio com Turnstile, rate limit e fila de pendências.
- Implementar painel de moderação, comparação antes/depois e aprovação manual.
- Adicionar notificação por e-mail.

### Etapa 5 — Qualidade e operação

- Criar relatório semanal de qualidade, duplicidades, registros antigos e links inválidos.
- Implementar backup automático para R2.
- Adicionar eventos, informações úteis e melhorias de busca.
- Revisar LGPD, termos de uso e política de privacidade.

## Dúvidas e riscos para aprovação

1. **Origem dos primeiros dados:** você já possui uma base CSV? Ela terá CNPJ, endereço estruturado, horários e fotos?
2. **Escopo de “produtos e serviços”:** serão apenas palavras-chave por empresa ou um catálogo estruturado por produto/serviço?
3. **Eventos:** quem será a fonte dos eventos e com que frequência serão atualizados?
4. **Imagens:** o MVP terá fotos de estabelecimentos? Se sim, qual limite por empresa e quem fará a curadoria?
5. **Identificador único:** o CNPJ será obrigatório para importação? Ele melhora muito a deduplicação, mas nem todo comércio informal o terá.
6. **Notificações:** qual e-mail será usado e você deseja receber alerta imediato para cada correção ou um resumo diário?
7. **LGPD:** será necessário um canal formal para solicitação de exclusão ou correção de dados pessoais do responsável pelo estabelecimento?
8. **PWA offline:** o objetivo é apenas instalação ou também consulta offline de empresas previamente visitadas?

O maior risco não é técnico, mas de **qualidade e governança dos dados**: sem uma política clara de fonte, revisão, duplicidade e atualização, o guia pode rapidamente acumular cadastros desatualizados. Por isso, a publicação deve permanecer sempre sob sua aprovação manual.