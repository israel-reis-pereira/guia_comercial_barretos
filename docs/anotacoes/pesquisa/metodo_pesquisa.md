# Diretório de Ferramentas de Pesquisa, Validação e Bases Científicas

## 1. Ferramentas com Inteligência Artificial (IA)

### Pesquisa Profunda e Motores de Busca com Fontes
* [Perplexity AI](https://www.perplexity.ai/) — Buscador conversacional focado em respostas fundamentadas com citações diretas.
* [Kimi Deep Research](https://www.kimi.com/en/deep-research) — Agente especializado em investigação profunda e geração de relatórios detalhados.
* [Google AI Mode](https://www.google.com/aimode) — Modo de pesquisa generativa integrado ao buscador do Google.
* [Bing Copilot Search](https://www.bing.com/copilotsearch/) — Experiência de busca inteligente da Microsoft com síntese de resultados da web.
* [You.com](https://you.com/) — Motor de busca e assistente de pesquisa multimodal com múltiplos modelos de IA.
* [Exa.ai](https://exa.ai/) — Buscador semântico projetado para encontrar conteúdos técnicos e estruturados na web.
* [Tavily](https://www.tavily.com/) — Mecanismo de busca otimizado para pesquisa factual e agentes de IA.

### Pesquisa Científica, Revisão de Literatura e Citações
* [Consensus](https://consensus.app/) — Motor de busca que extrai conclusões diretamente de artigos científicos revisados por pares.
* [Elicit](https://elicit.com/) — Assistente de pesquisa para revisão sistemática, extração de dados e síntese de artigos acadêmicos.
* [Scite.ai](https://scite.ai/) — Plataforma que analisa o contexto das citações (mostrando se um estudo apoia ou contesta outro).
* [Semantic Scholar](https://www.semanticscholar.org/) — Base científica gratuita com recursos de IA para descoberta e resumo de artigos.
* [ResearchRabbit](https://www.researchrabbit.ai/) — Ferramenta visual para mapear redes de autores e descobrir artigos relacionados.
* [Connected Papers](https://www.connectedpapers.com/) — Gerador de gráficos visuais para explorar a conexão entre trabalhos acadêmicos.
* [Litmaps](https://www.litmaps.com/) — Plataforma para monitoramento contínuo de literatura científica e mapas de citações.

### Programação e Pesquisa Técnica
* [Phind AI](https://phindai.org/) — Motor de busca e assistente especializado em código, debugging e documentação técnica.

### Modelos Generativos, Análise e Contraposição
* [ChatGPT](https://chatgpt.com/) — Assistente geral da OpenAI para análise, síntese, código e pesquisa profunda.
* [Claude](https://claude.ai/) — Modelo da Anthropic focado em raciocínio complexo, análise de documentos longos e programação.
* [Gemini](https://gemini.google.com/) — Assistente multimodal do Google integrado ao ecossistema de busca e produtividade.
* [DeepSeek](https://www.deepseek.com/en/) — Modelo de raciocínio avançado e código aberto com foco em lógica e desenvolvimento.
* [Microsoft Copilot](https://copilot.cloud.microsoft/) — Assistente corporativo e de produtividade integrado ao ambiente Microsoft.
* [Duck.ai](https://duck.ai/) — Interface privada e anônima do DuckDuckGo para acessar diferentes modelos de linguagem.

### Organização de Fontes e Avaliação de Modelos
* [Google NotebookLM](https://notebook.google.com/) — Caderno de pesquisa inteligente que analisa exclusivamente os documentos e fontes enviados por você.
* [Arena AI](https://arena.ai/) — Plataforma de comparação lado a lado e ranking oficial de desempenho entre modelos de IA.

---

## 2. Bases Científicas e Repositórios Tradicionais (Sem IA Generativa)

### Bibliotecas Digitais de Engenharia, Computação e Tecnologia
* [IEEE Xplore](https://ieeexplore.ieee.org/) — Biblioteca digital com artigos, normas e conferências em engenharia elétrica, eletrônica e computação.
* [ACM Digital Library](https://dl.acm.org/) — Principal repositório mundial voltado para ciência da computação e tecnologia da informação.

### Editoras e Bases Multidisciplinares
* [ScienceDirect](https://www.sciencedirect.com/) — Plataforma da Elsevier com acesso a periódicos científicos e livros técnicos revisados por pares.
* [SpringerLink](https://link.springer.com/) — Repositório global de artigos científicos, livros e protocolos de pesquisa da editora Springer.
* [Google Scholar (Google Acadêmico)](https://scholar.google.com/) — Indexador amplo de literatura acadêmica, teses, livros e artigos de diversas áreas.

### Acesso Aberto, Preprints e Metadados
* [arXiv](https://arxiv.org/) — Repositório de acesso aberto para *preprints* em computação, matemática, física e áreas correlatas.
* [DOAJ (Directory of Open Access Journals)](https://doaj.org/) — Diretório independente que indexa periódicos científicos de acesso aberto e alta qualidade.
* [OpenAlex](https://openalex.org/) — Catálogo aberto e gratuito do sistema global de pesquisa científica, autores e instituições.
* [Crossref](https://www.crossref.org/) — Agência oficial de registro de DOI e metadados para publicações acadêmicas e científicas.

---

## 3. Exemplar de auditoria para classificar se uma stack é ideal a tal projeto especifico/exemplar

# AUDITORIA TECNOLÓGICA — STACK IDEAL PARA UMA PLATAFORMA LOCAL DE BARRETOS-SP

Atue como arquiteto de software sênior, especialista em aplicações web, PWA, infraestrutura Cloud e engenharia de software.

## 1. CONTEXTO DO PROJETO

Estou desenvolvendo uma plataforma digital independente para Barretos-SP, com foco em atender moradores e valorizar os negócios locais.

O objetivo principal é permitir que qualquer cidadão encontre rapidamente comércios, produtos e serviços.

A plataforma deverá contemplar inicialmente dez categorias:
1. Alimentação (padarias, restaurantes, açougues).
2. Mercados.
3. Farmácias.
4. Beleza.
5. Vestuário.
6. Automotivo (oficinas, autopeças).
7. Construção.
8. Agro.
9. Saúde.
10. Pets.

Funcionalidades futuras:
- Busca por estabelecimentos, produtos e serviços.
- Filtros por categoria e localização.
- Páginas individuais dos estabelecimentos.
- Eventos e agenda comunitária.
- Oportunidades de emprego.
- Informações úteis da cidade.
- Formulário para comerciantes solicitarem correções.
- Painel administrativo para cadastro e verificação manual.
- PWA instalável em celulares.
- Notificações push mediante autorização do usuário.
- Experiência parcialmente offline.

O público inicial são os moradores de Barretos. A operação será conduzida inicialmente por um único desenvolvedor, com orçamento reduzido e preferência por serviços gratuitos.

## 2. STACK ATUAL A SER AUDITADA

- Astro: interface e páginas.
- Cloudflare Workers: backend e APIs.
- Cloudflare D1: banco de dados.
- Cloudflare R2: armazenamento de imagens.
- Registro.br: domínio.
- PWA: instalação e experiência de aplicativo.

Não considere essa stack aprovada antecipadamente.

## 3. OBJETIVO DA PESQUISA

Determine se essa combinação é realmente a melhor escolha técnica para o projeto.

Compare com alternativas relevantes, incluindo outras tecnologias de frontend, backend, bancos de dados, hospedagem e soluções PWA.

Avalie:
- Facilidade de desenvolvimento para iniciante.
- Complexidade de manutenção individual.
- Desempenho e SEO.
- Segurança e proteção de dados.
- Escalabilidade.
- Custos reais e limites gratuitos.
- Dependência de fornecedores (vendor lock-in).
- Integração entre serviços.
- Backup e recuperação.
- Busca eficiente por estabelecimentos e produtos.
- Geolocalização e mapas.
- Notificações push.
- Compatibilidade Android e iOS.
- Funcionamento offline.
- Facilidade de expansão futura.

## 4. REGRAS DA PESQUISA

1. Consulte documentação oficial atualizada das tecnologias.
2. Priorize documentação dos próprios fornecedores.
3. Não invente preços, limites ou funcionalidades.
4. Diferencie recursos gratuitos, cotas gratuitas e serviços pagos.
5. Considere o cenário de um único desenvolvedor.
6. Evite arquitetura excessivamente complexa.
7. Não recomende tecnologias apenas por popularidade.
8. Considere LGPD, acessibilidade e segurança desde a arquitetura.

## 5. RESULTADO OBRIGATÓRIO

Apresente:

1. Diagnóstico da stack atual: adequada, parcialmente adequada ou inadequada.
2. Comparação objetiva com alternativas.
3. Melhor stack recomendada e justificativa.
4. Arquitetura proposta, com representação visual.
5. Custos estimados e limitações do plano gratuito.
6. Riscos técnicos e pontos de atenção.
7. Estratégia para transformar a plataforma em PWA.
8. Plano de evolução dividido em MVP, segunda fase e expansão.
9. Tecnologias que não precisam ser implementadas inicialmente.
10. Links oficiais das documentações utilizadas.

## 6. CRITÉRIO FINAL DE DECISÃO

A recomendação deve priorizar simplicidade, segurança, baixo custo, manutenção individual e possibilidade de crescimento.

Não quero a arquitetura mais sofisticada do mercado. Quero a arquitetura tecnicamente mais adequada ao problema real.

Se a stack atual for suficiente, recomende mantê-la. Se houver alternativa melhor, explique os ganhos, custos e dificuldades de migração.

Finalize com uma decisão técnica fundamentada, sem respostas genéricas e sem favorecer tecnologias previamente escolhidas.

---

## 4. Exemplar de auditoria para uma pesquisa estratégica de tal projeto especifico/exemplar

# PESQUISA ESTRATÉGICA — 10 PROJETOS DIGITAIS PARA BARRETOS-SP

Atue como analista de negócios, pesquisador de mercado e especialista em desenvolvimento de produtos digitais.

## 1. OBJETIVO

Identificar os 10 segmentos econômicos com maior presença de estabelecimentos ativos em Barretos-SP e, com base neles, propor 10 projetos digitais simples, úteis e viáveis.

## 2. FONTES OBRIGATÓRIAS

Utilize exclusivamente fontes oficiais para identificar e classificar os segmentos econômicos:

- Receita Federal — Dados abertos do CNPJ: https://dados.gov.br/dados/conjuntos-dados/cadastro-nacional-da-pessoa-juridica---cnpj
- IBGE — CEMPRE: https://www.ibge.gov.br/estatisticas/economicas/comercio/9016-estatisticas-do-cadastro-central-de-empresas.html
- IBGE — SIDRA: https://sidra.ibge.gov.br/
- CONCLA — Classificação CNAE: https://concla.ibge.gov.br/

Município: Barretos-SP.
Código IBGE: 3505500.

Utilize a base oficial mais recente disponível, identificando sua competência e data de referência.

## 3. IDENTIFICAÇÃO DOS 10 SEGMENTOS

1. Levante os estabelecimentos com situação cadastral ativa.
2. Agrupe as atividades econômicas por CNAE.
3. Identifique os 10 segmentos com maior quantidade de estabelecimentos.
4. Apresente quantidade, participação percentual e principais CNAEs de cada segmento.
5. Diferencie matrizes, filiais e empresas.
6. Explique limitações dos dados.

Não confunda quantidade de estabelecimentos com demanda dos consumidores ou popularidade comercial.

## 4. CRIAÇÃO DOS PROJETOS

Crie exatamente 10 propostas, uma para cada segmento identificado.

Cada projeto deve:
- Resolver uma necessidade concreta de moradores ou comerciantes.
- Ser simples de desenvolver e manter por uma pessoa.
- Preferencialmente utilizar tecnologias e serviços gratuitos.
- Ter potencial de utilização frequente.
- Valorizar pequenos negócios e profissionais locais.
- Possuir possibilidade de evolução futura.

Considere ideias como diretórios comerciais, localização de produtos, comparação de preços, serviços locais, agendas e oportunidades, mas não fique limitado a elas.

## 5. DESCRIÇÃO OBRIGATÓRIA

Para cada projeto, apresente:
1. Nome e objetivo.
2. Problema que resolve.
3. Público beneficiado.
4. Funcionalidades essenciais.
5. Como gerar valor ao segmento econômico correspondente.
6. Tecnologias gratuitas recomendadas.
7. Complexidade de implementação.
8. Possibilidade de monetização futura, sem comprometer o acesso gratuito do cidadão.

## 6. CRITÉRIOS TÉCNICOS

Considere Astro, Cloudflare Workers, D1, R2 e PWA como tecnologias candidatas, sem assumir que sejam obrigatórias.

Priorize LGPD, acessibilidade, segurança, desempenho e manutenção simples.

## 7. RESULTADO FINAL

Apresente:
- Ranking estatístico dos 10 segmentos, com fontes oficiais.
- Tabela comparativa dos 10 projetos.
- Descrição individual de cada proposta.
- Estimativa de complexidade e custo inicial.
- Quais projetos podem compartilhar a mesma infraestrutura.
- Quais apresentam necessidades que merecem validação presencial.
- Referências e links das fontes consultadas.

Não invente estatísticas, não escolha segmentos por intuição e não recomende projetos apenas porque são populares em outras cidades.

A prioridade é descobrir oportunidades reais na economia de Barretos e transformá-las em soluções digitais práticas.
