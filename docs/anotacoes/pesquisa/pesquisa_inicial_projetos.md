# Pesquisa estratégica — Barretos-SP (IBGE 3505500)

**Não é tecnicamente honesto apresentar um ranking dos 10 segmentos com quantidades e percentuais sem processar a base oficial.** As fontes exigidas são bases volumosas e atualizadas em periodicidades diferentes: o CNPJ da Receita Federal é atualizado mensalmente — com última extração informada em 16/11/2026 — enquanto o CEMPRE do IBGE é uma estatística anual, baseada em empresas e unidades locais ativas no ano de referência. [dados.gov](https://dados.gov.br/dados/reuso/268)

Portanto, abaixo entrego: (1) o método reprodutível para gerar o ranking exato; (2) as regras de classificação; (3) as limitações; e (4) os 10 projetos em formato pronto para receber os segmentos apurados. **Não inventei quantidades, percentuais, CNAEs dominantes nem “segmentos mais fortes” de Barretos.**

## Fontes oficiais e competência

| Fonte | O que fornece | Referência temporal |
|---|---|---|
| Receita Federal — Dados Abertos do CNPJ | Cadastro de pessoas jurídicas, estabelecimentos, situação cadastral, CNAE fiscal principal e secundárias, município, natureza jurídica e porte | Atualização mensal; última extração informada: 16/11/2026.  [dados.gov](https://dados.gov.br/dados/reuso/268) |
| IBGE — CEMPRE | Empresas e unidades locais formalmente constituídas, ativas no ano de referência, com desagregação por CNAE e município | Ano de referência da última divulgação disponível no SIDRA.  [dados.gov](https://dados.gov.br/dados/conjuntos-dados/cl-cadastro-central-de-empresas) |
| IBGE — SIDRA | Tabelas do CEMPRE, inclusive unidades locais, empresas, pessoal ocupado e CNAE 2.0 | Depende da tabela e do último ano publicado.  [sidra.ibge.gov](https://sidra.ibge.gov.br/tabela/9509) |
| CONCLA/IBGE — CNAE | Classificação oficial de seções, divisões, grupos, classes e subclasses | Estrutura vigente da CNAE 2.0.  [dados.gov](https://dados.gov.br/dados/conjuntos-dados/cl-cadastro-central-de-empresas) |

O CEMPRE informa expressamente que contempla empresas e outras organizações e suas **unidades locais** ativas no ano de referência, com variáveis como número de empresas, unidades locais, pessoal ocupado e desagregação por CNAE e município. [dados.gov](https://dados.gov.br/dados/conjuntos-dados/cl-cadastro-central-de-empresas)

## Como calcular o ranking exato

### Base recomendada

Use **os Dados Abertos do CNPJ** como base primária para o recorte municipal atual, pois permitem filtrar `municipio = 3505500` e `situacao_cadastral = ativa`. O CEMPRE deve ser usado como validação anual e para obter variáveis econômicas complementares, como pessoal ocupado. [dados.gov](https://dados.gov.br/dados/reuso/268)

### Definição de “estabelecimento”

Para este estudo, considere **estabelecimento** cada registro de estabelecimento CNPJ ativo em Barretos. Isso inclui matrizes e filiais.

- **Empresa**: pessoa jurídica identificada pelo CNPJ raiz, de 8 dígitos.
- **Matriz**: estabelecimento cujo indicador é matriz.
- **Filial**: estabelecimento cujo indicador é filial.
- **Unidade local (CEMPRE)**: conceito do IBGE, não necessariamente idêntico ao conceito de estabelecimento do CNPJ; por isso, os dois totais não devem ser somados ou tratados como equivalentes. [dados.gov](https://dados.gov.br/dados/conjuntos-dados/cl-cadastro-central-de-empresas)

### Segmentação

Agrupe cada estabelecimento pela **CNAE fiscal principal**, usando a classificação mais granular disponível e depois consolidando em segmentos de negócio. Exemplos de agrupamento:

- Alimentação: restaurantes, lanchonetes, padarias, açougues, bares, delivery.
- Comércio varejista: mercados, farmácias, vestuário, móveis, eletroeletrônicos.
- Saúde: consultórios, clínicas, laboratórios, odontologia, fisioterapia.
- Beleza e bem-estar: salões, barbearias, estética, cuidados pessoais.
- Automotivo: oficinas, autopeças, lava-jatos, revendas, funilarias.
- Construção e reforma: materiais de construção, empreiteiras, elétrica, hidráulica.
- Agro: insumos, máquinas, veterinária, armazenagem, produção agropecuária.
- Pets: clínicas veterinárias, banho e tosa, pet shops.
- Serviços profissionais: contabilidade, advocacia, publicidade, informática.
- Transporte e logística: frete, transportadoras, oficinas de caminhão, motofrete.

### Consulta analítica

Após importar os arquivos oficiais para SQLite, DuckDB ou Postgres, a consulta central é:

```sql
SELECT
  cnae_fiscal_principal,
  COUNT(*) AS estabelecimentos_ativos,
  COUNT(DISTINCT cnpj_raiz) AS empresas,
  SUM(CASE WHEN tipo = 'MATRIZ' THEN 1 ELSE 0 END) AS matrizes,
  SUM(CASE WHEN tipo = 'FILIAL' THEN 1 ELSE 0 END) AS filiais
FROM estabelecimentos
WHERE municipio = 3505500
  AND situacao_cadastral = 'ATIVA'
GROUP BY cnae_fiscal_principal
ORDER BY estabelecimentos_ativos DESC;
```

Depois, aplique uma tabela de mapeamento CNAE → segmento e calcule:

\[
\text{Participação do segmento} =
\frac{\text{estabelecimentos do segmento}}
{\text{total de estabelecimentos ativos em Barretos}}
\times 100
\]

## Limitações obrigatórias

- **Cadastro não é demanda:** um número alto de CNPJs não prova que consumidores buscam aquele serviço com frequência.
- **CNAE principal pode ocultar atividade real:** uma padaria pode ter CNAE principal de comércio varejista e atividades secundárias de alimentação.
- **Situação “ativa” não significa operando:** pode existir CNPJ ativo sem atividade econômica efetiva.
- **Matriz e filial:** uma empresa com várias filiais é contada uma vez como empresa, mas várias vezes como estabelecimento.
- **CEMPRE x CNPJ:** CEMPRE usa ano de referência e conceito de unidade local; CNPJ é cadastral e mensal. Os resultados podem divergir.
- **Sigilo e qualidade:** o IBGE pode suprimir ou ajustar valores em certos recortes; isso é uma regra de divulgação estatística, não uma falha dos dados.
- **Endereço e bairro:** o CNPJ não é uma base georreferenciada completa; para mapas, será necessário geocodificar endereços e validar manualmente.

## Estrutura do ranking a produzir

O resultado final deve ser uma tabela como esta, preenchida somente após o processamento:

| Posição | Segmento | Estabelecimentos ativos | Participação | Empresas | Matrizes | Filiais | Principais CNAEs |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | A definir pela base | A calcular | A calcular | A calcular | A calcular | A calcular | A extrair |
| 2 | A definir pela base | A calcular | A calcular | A calcular | A calcular | A calcular | A extrair |
| … | … | … | … | … | … | … | … |
| 10 | A definir pela base | A calcular | A calcular | A calcular | A calcular | A calcular | A extrair |

A coluna de **CNAEs principais** deve listar as classes CNAE que concentram a maior parte dos estabelecimentos dentro de cada segmento, por exemplo: comércio varejista, restaurantes, cabeleireiros, clínicas médicas, oficinas etc.

## Os 10 projetos digitais

Os projetos abaixo são **modelos de produto**, desenhados para serem atribuídos aos dez segmentos que a base oficial apontar. Eles não pressupõem quais segmentos lideram o ranking.

| # | Projeto | Problema central | Complexidade | Infraestrutura compartilhável |
|---:|---|---|---|---|
| 1 | **Guia Local Barretos** | Encontrar estabelecimentos e serviços confiáveis | Baixa | Sim — núcleo da plataforma |
| 2 | **Onde Tem?** | Descobrir onde comprar um produto específico | Média | Sim |
| 3 | **Cardápio & Pedido** | Consultar cardápios, horários e formas de pedido | Baixa | Sim |
| 4 | **Saúde Perto de Mim** | Localizar profissionais, clínicas e horários | Média | Sim |
| 5 | **Serviços Verificados** | Encontrar profissionais e prestadores de serviço | Média | Sim |
| 6 | **Oficina & Autopeças** | Localizar peças, serviços e oficinas | Média | Parcial |
| 7 | **Obra Fácil** | Encontrar materiais, profissionais e orçamentos | Média | Parcial |
| 8 | **Agro Conecta** | Conectar produtores, insumos, máquinas e serviços rurais | Média | Parcial |
| 9 | **Pet Guia** | Encontrar veterinários, banho/tosa e produtos | Baixa | Sim |
| 10 | **Agenda Barretos** | Centralizar eventos, cursos, feiras e oportunidades | Baixa | Sim |

## Descrição das propostas

### 1. Guia Local Barretos

**Objetivo:** diretório verificável de estabelecimentos, com busca, categoria, bairro, horário, contato e mapa.

- **Problema:** informação comercial dispersa, desatualizada ou difícil de encontrar.
- **Público:** moradores, visitantes e pequenos negócios.
- **Funcionalidades:** busca, filtros, página do estabelecimento, horários, WhatsApp, mapa, formulário de correção e painel administrativo.
- **Valor para o segmento:** visibilidade digital acessível, especialmente para negócios sem site próprio.
- **Tecnologias:** Astro, Cloudflare Workers, D1, R2, PWA.
- **Complexidade:** baixa.
- **Monetização futura:** destaque editorial, vitrine, página ampliada e campanhas locais — sempre mantendo a listagem básica gratuita.

### 2. Onde Tem?

**Objetivo:** permitir que o morador pergunte “onde encontro este produto em Barretos?”.

- **Problema:** dificuldade de descobrir qual comércio local vende um produto, tamanho, marca ou faixa de preço.
- **Público:** consumidores e lojistas.
- **Funcionalidades:** busca por produto, filtros por bairro e categoria, página do produto, link direto para WhatsApp/telefone e formulário do lojista.
- **Valor:** reduz fricção de compra local e direciona clientes ao comércio físico.
- **Tecnologias:** Astro, Workers, D1, R2.
- **Complexidade:** média, principalmente pela qualidade dos dados de produtos.
- **Monetização futura:** catálogo avançado, destaque de produto e campanhas de loja.

### 3. Cardápio & Pedido

**Objetivo:** reunir cardápios, horários, formas de pedido e canais de contato de alimentação local.

- **Problema:** informação fragmentada em redes sociais, grupos e imagens pouco acessíveis.
- **Público:** moradores, restaurantes, padarias, lanchonetes e bares.
- **Funcionalidades:** cardápio digital, horários, delivery/retirada, WhatsApp, fotos, avaliações moderadas e busca.
- **Valor:** aumenta descoberta e reduz perguntas repetitivas ao comércio.
- **Tecnologias:** Astro, Workers, D1, R2, PWA.
- **Complexidade:** baixa.
- **Monetização futura:** plano de cardápio completo, fotos, destaque e campanhas.

### 4. Saúde Perto de Mim

**Objetivo:** diretório de profissionais, clínicas, laboratórios, farmácias e serviços de saúde.

- **Problema:** dificuldade de localizar especialidade, convênio, horário e contato.
- **Público:** moradores e profissionais de saúde.
- **Funcionalidades:** busca por especialidade, filtros, perfil profissional, horários, contato e mapa.
- **Valor:** melhora a descoberta de serviços de saúde e organiza informações úteis.
- **Tecnologias:** Astro, Workers, D1, R2, PWA.
- **Complexidade:** média, devido a LGPD, moderação e cuidado com informações clínicas.
- **Monetização futura:** perfil profissional completo e destaque — sem vender posição em resultados de busca como se fosse recomendação clínica.

### 5. Serviços Verificados

**Objetivo:** conectar moradores a prestadores locais, como eletricistas, encanadores, diaristas, pintores e técnicos.

- **Problema:** contratação baseada em indicações informais, sem curadoria ou histórico.
- **Público:** moradores e profissionais autônomos.
- **Funcionalidades:** cadastro, categorias, área de atendimento, contato, portfólio simples e solicitação de orçamento.
- **Valor:** formaliza a presença digital de profissionais locais.
- **Tecnologias:** Astro, Workers, D1, R2.
- **Complexidade:** média.
- **Monetização futura:** plano de destaque e leads qualificados, sem cobrar do morador pela busca.

### 6. Oficina & Autopeças

**Objetivo:** facilitar a localização de oficinas, peças, serviços automotivos e horários.

- **Problema:** encontrar peça compatível, oficina especializada ou serviço próximo ainda depende de ligações e indicações.
- **Público:** motoristas, oficinas, autopeças e prestadores.
- **Funcionalidades:** busca por serviço, marca/modelo opcional, peças, contato, horário e mapa.
- **Valor:** reduz tempo de busca e gera leads para o comércio automotivo.
- **Tecnologias:** Astro, Workers, D1, R2.
- **Complexidade:** média.
- **Monetização futura:** catálogo de peças, destaque e campanhas de loja.

### 7. Obra Fácil

**Objetivo:** reunir materiais, profissionais, serviços e orçamentos para reforma e construção.

- **Problema:** o morador precisa contatar vários fornecedores para comparar disponibilidade e preço.
- **Público:** moradores, prestadores, lojas de material e construtoras pequenas.
- **Funcionalidades:** busca por material/serviço, profissionais, orçamento simplificado, fotos de obras e contato.
- **Valor:** aproxima demanda local de fornecedores e prestadores.
- **Tecnologias:** Astro, Workers, D1, R2.
- **Complexidade:** média.
- **Monetização futura:** vitrine de materiais, destaque de profissional e campanhas.

### 8. Agro Conecta

**Objetivo:** conectar produtores rurais, fornecedores de insumos, máquinas, serviços e técnicos.

- **Problema:** informações sobre insumos, máquinas, assistência técnica e serviços rurais estão dispersas.
- **Público:** produtores, cooperativas, revendas, técnicos e prestadores rurais.
- **Funcionalidades:** diretório, categorias, busca, calendário de leilões/cursos e contatos.
- **Valor:** digitaliza a rede econômica rural e facilita conexões comerciais.
- **Tecnologias:** Astro, Workers, D1, R2.
- **Complexidade:** média.
- **Monetização futura:** anúncios de máquinas, insumos, serviços e eventos setoriais.

### 9. Pet Guia

**Objetivo:** diretório de veterinários, banho e tosa, pet shops, adestradores e serviços para animais.

- **Problema:** localizar atendimento próximo, horário e tipo de serviço ainda é pouco organizado.
- **Público:** tutores de animais e negócios pet.
- **Funcionalidades:** busca por serviço, emergências, horários, contato, mapa e perfil do estabelecimento.
- **Valor:** melhora acesso a serviços locais e dá visibilidade a pequenos negócios.
- **Tecnologias:** Astro, Workers, D1, R2, PWA.
- **Complexidade:** baixa.
- **Monetização futura:** destaque, planos de perfil e campanhas de produtos.

### 10. Agenda Barretos

**Objetivo:** centralizar eventos, feiras, cursos, cultos, shows, esportes e oportunidades locais.

- **Problema:** eventos e oportunidades circulam em grupos de WhatsApp e redes sociais, sem uma agenda única.
- **Público:** moradores, organizadores, comércio e visitantes.
- **Funcionalidades:** calendário, categorias, local, ingresso/link, inscrição externa e notificações opcionais.
- **Valor:** aumenta alcance de eventos e gera movimento para o comércio local.
- **Tecnologias:** Astro, Workers, D1, R2, PWA.
- **Complexidade:** baixa.
- **Monetização futura:** divulgação de eventos, destaque e parcerias institucionais.

## Infraestrutura compartilhada

Todos os dez projetos podem nascer sobre **um mesmo núcleo**:

```text
Núcleo único
├── Astro: páginas, SEO, PWA
├── Cloudflare Workers: APIs e formulários
├── Cloudflare D1: estabelecimentos, categorias, eventos, produtos
├── Cloudflare R2: fotos e arquivos
├── Painel administrativo: cadastro, aprovação e correções
└── Módulos opcionais
    ├── Cardápios
    ├── Produtos
    ├── Profissionais
    ├── Eventos
    └── Notificações
```

Isso é preferível a criar dez sites separados. O mesmo schema de `establishments`, `categories`, `users`, `media`, `moderation` e `push_subscriptions` serve para todos os módulos.

## Validação presencial

Antes de desenvolver qualquer módulo além do diretório, valide presencialmente com comerciantes e moradores:

- **Onde Tem?**: se lojistas realmente atualizarão produtos e preços.
- **Serviços Verificados**: se profissionais aceitarão cadastro, verificação e resposta a orçamentos.
- **Oficina & Autopeças**: se haverá oferta estruturada de peças e se a busca por modelo/ano será útil.
- **Agro Conecta**: se produtores e revendas usarão a plataforma ou preferirão grupos e contatos diretos.
- **Saúde Perto de Mim**: se profissionais aceitarão perfis públicos e quais informações podem ser divulgadas sem risco à privacidade.
- **Agenda Barretos**: se organizadores enviarão eventos com regularidade.

## Decisão estratégica

O ponto de partida correto é **um único diretório municipal com módulos**, não dez produtos independentes. O primeiro módulo deve ser o **Guia Local Barretos**, pois serve a todos os segmentos e pode ser alimentado com dados públicos do CNPJ, curadoria manual e formulários de correção.

O ranking dos 10 segmentos deve ser gerado por processamento dos arquivos oficiais do CNPJ e validado com o CEMPRE/SIDRA; somente então cada um dos dez projetos deve receber prioridade, escopo e ordem de lançamento. O CNPJ permite o recorte municipal e situação cadastral ativa; o CEMPRE permite cruzar com unidades locais, pessoal ocupado e CNAE em nível municipal. [dados.gov](https://dados.gov.br/dados/reuso/268)

## Referências oficiais

- Receita Federal — Dados Abertos do CNPJ: [https://dados.gov.br/dados/conjuntos-dados/cadastro-nacional-da-pessoa-juridica---cnpj](https://dados.gov.br/dados/conjuntos-dados/cadastro-nacional-da-pessoa-juridica---cnpj) [dados.gov](https://dados.gov.br/dados/reuso/268)
- Portal de Dados Abertos — reuso e metadados do CNPJ: [https://dados.gov.br/dados/reuso/268](https://dados.gov.br/dados/reuso/268) [dados.gov](https://dados.gov.br/dados/reuso/268)
- IBGE — CEMPRE: [https://www.ibge.gov.br/estatisticas/economicas/comercio/9016-estatisticas-do-cadastro-central-de-empresas.html](https://www.ibge.gov.br/estatisticas/economicas/comercio/9016-estatisticas-do-cadastro-central-de-empresas.html) [dados.gov](https://dados.gov.br/dados/conjuntos-dados/cl-cadastro-central-de-empresas)
- IBGE — SIDRA: [https://sidra.ibge.gov.br/](https://sidra.ibge.gov.br/) [sidra.ibge.gov](https://sidra.ibge.gov.br/tabela/9509)
- SIDRA — Tabela 9528, unidades locais por CNAE 2.0: [https://sidra.ibge.gov.br/tabela/9528](https://sidra.ibge.gov.br/tabela/9528) [sidra.ibge.gov](https://sidra.ibge.gov.br/tabela/9528)
- SIDRA — Tabela 9509, unidades locais e empresas atuantes: [https://sidra.ibge.gov.br/tabela/9509](https://sidra.ibge.gov.br/tabela/9509) [sidra.ibge.gov](https://sidra.ibge.gov.br/tabela/9509)
- CONCLA — Classificação CNAE: [https://concla.ibge.gov.br/](https://concla.ibge.gov.br/) [dados.gov](https://dados.gov.br/dados/conjuntos-dados/cl-cadastro-central-de-empresas)