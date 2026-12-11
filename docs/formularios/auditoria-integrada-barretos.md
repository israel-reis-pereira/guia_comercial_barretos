# Auditoria Integrada — Instrumentos de Coleta Empresarial de Barretos-SP

## 1. Identificação e Objetivo da Auditoria

Esta auditoria avalia, de forma individual e integrada, os quatro instrumentos documentais preparados para a coleta presencial de dados empresariais em Barretos-SP: **Formulário 1 — Mapa Comercial** (`Formulário 1 — Mapa Comercial.md`), **Formulário 2 — Mapa de Trabalho** (`Formulário 2 — Mapa de Trabalho.md`), **Formulário 3 — Dores das empresas** (`Formulário 3 — Dores das empresas.md`) e o **Termo de Autorização** (`autorizacao_modelo.md`). O exame abrange integralmente textos introdutórios, campos, tipos de resposta, regras de obrigatoriedade, observações operacionais e cláusulas de autorização presentes nos arquivos originais, sem alterá-los.

O objetivo central é diagnosticar falhas estruturais, redundâncias, lacunas de especificação, contradições lógicas, gargalos de experiência de preenchimento (UX), fragilidades para importação e organização em sistemas, e não conformidades ou omissões relacionadas à privacidade e à Lei Geral de Proteção de Dados Pessoais (LGPD), fornecendo uma base técnica rastreável para correção e aprovação antes da aplicação em campo.

Para evitar presunções não comprovadas e garantir rigor decisório, os apontamentos deste relatório distinguem explicitamente quatro categorias analíticas:

*   **Requisitos**: condições mínimas de integridade lógica, consistência documental, qualidade de dados ou conformidade legal que os instrumentos precisam atender antes de operar.
*   **Decisões**: escolhas de negócio, governança, escopo ou operação que não podem ser inferidas dos arquivos e exigem definição expressa dos responsáveis pelo projeto.
*   **Hipóteses**: interpretações técnicas sobre possíveis intenções de uso ou riscos prováveis decorrentes da redação atual, sempre sinalizadas como suposições a validar.
*   **Recomendações**: propostas práticas de ajuste de redação, ordenação, estrutura de campos e fluxo operacional derivadas diretamente das evidências encontradas nos documentos.

---

## 2. Diagnóstico Individual dos Quatro Documentos

A análise individual revela que cada instrumento apresenta maturidade desigual e sinais de edição incremental sem revisão final unificada. Enquanto o Formulário 1 concentra o maior volume de campos e sobreposições acumuladas, o Formulário 2 carece de controles mínimos de validação e privacidade, o Formulário 3 contém uma contradição crítica de consentimento, e o Termo de Autorização mostra-se insuficiente e desalinhado em escopo.

### 2.1 Formulário 1 — Mapa Comercial (`Formulário 1 — Mapa Comercial.md`)

O Formulário 1 destina-se a cadastrar ou atualizar informações de comércios, serviços e empresas de Barretos, com revisão prévia à publicação. O documento reúne 37 campos em tabela, um texto introdutório e uma cláusula de autorização transcrita entre aspas ao final do arquivo. Sua principal fragilidade é a desorganização sequencial e o acúmulo de campos sobrepostos — *(Hipótese)*: a disposição atual sugere que novos blocos (como oferta detalhada, tipo de solicitação, relação com o negócio e consentimentos específicos) foram anexados ao final do formulário ao longo de revisões sucessivas, sem reordenação nem depuração do conjunto original.

| Referência no Documento | Natureza do Achado | Diagnóstico Rastreado |
| :--- | :--- | :--- |
| Texto introdutório ("Campos marcados com * são obrigatórios.") | Inconsistência formal | Nenhum campo da tabela possui o símbolo `*` em seu rótulo; a obrigatoriedade é indicada apenas na coluna `Obrigatório` (`Sim` / `Não`), gerando divergência entre instrução e estrutura. |
| `É acessível para cadeirantes` (linhas 20 e 21 da tabela) | Duplicidade literal com opções conflitantes | O mesmo rótulo aparece duas vezes em sequência: na primeira ocorrência com `Sim / Parcialmente / Não / Não informado` e, na segunda, com `Sim / Não / Não informado`. |
| `Categoria principal`, `Categoria secundaria` e `Outra categoria` | Lacuna de opções e grafia | Não constam as opções predefinidas de categoria no documento; `Outra categoria` menciona `"Aparece apenas se escolher 'Outro'"`, mas a opção `"Outro"` não está documentada. Há ausência de acento em `Categoria secundaria`. |
| `Tipo de atendimento` vs. `Possui estabelecimento físico aberto ao público?` | Sobreposição e ambiguidade lógica | Ambas as perguntas são obrigatórias e tratam da natureza física do atendimento. Um negócio `Híbrido` sem porta aberta ao público (por exemplo, produção sob encomenda com entrega) pode gerar respostas ambíguas para os campos condicionais seguintes. |
| `Bairro`, `Endereço`, `Bairros atendidos`, `Cidades atendidas` | Condicionais incompletas e padronização ausente | `Bairro` exige `"estabelecimento fisico em Barretos"` e `Endereço` exige `"estabelecimento fisico aberto"`, critérios distintos; ambos estão marcados como `Obrigatório: Não`, quando deveriam ser obrigatórios sob condição. `Bairros atendidos` restringe-se a `"negocios que atendem no end do cliente"`, omitindo `Híbrido`, e não traz lista de bairros. `Cidades atendidas` é `Texto curto` sem orientação de separador para múltiplas cidades. |
| `WhatsApp`, `Telefone`, `Instagram`, `Site` | Qualidade de dado e finalidade | `WhatsApp`, `Telefone` e `Instagram` são `Texto curto` sem máscara, padrão de DDD ou formato (`@usuario` vs. URL), e não esclarecem se serão exibidos publicamente no guia. |
| `Horário de funcionamento` | Tipo de dado inadequado para sistema | Configurado como `Parágrafo` livre (`Ex.: "Seg a sex, 8h às 18h"`), dificultando padronização, busca por horário de funcionamento e validação na importação. |
| `Descrição curta` vs. `O que sua empresa oferece?`, `Principais produtos`, `Principais serviços`, `Marcas ou linhas de produtos trabalhadas` | Redundância severa e deslocamento de ordem | Cinco campos textuais (quatro em `Parágrafo`) pedem informações semelhantes sobre a oferta do negócio. Além disso, os quatro últimos aparecem após `Autorizo a publicação`, `Nome de quem enviou` e `E-mail ou WhatsApp de contato`. |
| `Foto ou logo` | Lacuna técnica | Tipo `Upload` sem especificação de formatos aceitos, tamanho máximo, resolução ou orientação. |
| `Nome de quem enviou`, `E-mail ou WhatsApp de contato`, `Canal de contato` | Quebra de ordem e mistura de tipos | `E-mail ou WhatsApp de contato` orienta `"Informar o contato correspondente à opção selecionada"`, porém o campo seletor (`Canal de contato`: `WhatsApp / E-mail`) aparece apenas oito linhas abaixo. Além disso, reunir e-mail e telefone em um único campo impede validação automática de formato. |
| `Tipo de solicitação` e `Relação com o negócio` | Posicionamento tardio | Localizados nos campos 32 e 33, ao final do formulário. Em casos de `Atualização` ou `Correção de informação`, o respondente já teria percorrido quase todo o questionário antes de indicar que não é um `Novo cadastro`. |
| `Autorizo a publicação`, `Autorizo a publicação das informações comerciais`, `Autorizo o uso da imagem enviada`, `Ciência do aviso de privacidade` e texto final citado | Redundância e fragmentação de consentimento | Existem duas caixas obrigatórias de autorização para publicação (`Autorizo a publicação` como termo simples e `Autorizo a publicação das informações comerciais` como autorização específica), uma caixa opcional de imagem, uma caixa de ciência de aviso de privacidade (sem o texto ou link real do aviso no arquivo) e um parágrafo longo ao final referindo-se ao `"Guia Comercial de Barretos"`. |

### 2.2 Formulário 2 — Mapa de Trabalho (`Formulário 2 — Mapa de Trabalho.md`)

O Formulário 2 tem como finalidade a divulgação de vagas em Barretos por empresas, lojas, clínicas, prestadores de serviço e recrutadores, também prevendo revisão antes da publicação. Embora possua estrutura mais enxuta (22 campos) e sequência mais coerente que o Formulário 1, apresenta lacunas relevantes de taxonomia fechada, validação de elegibilidade da vaga, controle de veracidade do anunciante e conformidade com privacidade.

| Referência no Documento | Natureza do Achado | Diagnóstico Rastreado |
| :--- | :--- | :--- |
| Texto introdutório | Omissão de sinalização e privacidade | Informa revisão prévia à publicação, mas não explica como campos obrigatórios são sinalizados (ao contrário do Formulário 1) e não menciona aviso de privacidade ou canal de remoção. |
| `Nome da empresa` | Desconexão de chave entre sistemas | Campo `Texto curto` livre, sem CNPJ, identificador único ou vínculo com o cadastro do `Formulário 1 — Mapa Comercial`, abrindo margem para duplicidade e grafias divergentes na importação. |
| `Área`, `Bairro ou região`, `Faixa salarial`, `Benefícios` | Listas abertas ou incompletas | As observações usam `"etc."` (`Comércio, saúde, indústria, TI, administração etc.`, `"até R\$ 2 mil", "R\$ 2 mil a R\$ 3 mil", etc.`, `Vale-transporte, vale-refeição, plano, comissão, etc.`), indicando ausência de taxonomia fechada. `Bairro ou região` não lista as opções válidas, e `Benefícios` mistura `"comissão"` (remuneração variável) com benefícios, além de usar `"plano"` de forma ambígua. |
| `Bairro ou região` (obrigatório) vs. `Modalidade` (`Remoto`) | Atrito condicional | Exige `Bairro ou região` como obrigatório mesmo se a vaga for `Remoto`, sem opção `"Não se aplica / Remoto"`. |
| `Experiência exigida` e `Faixa salarial` | Sobreposição de faixas numéricas | Em `Experiência exigida`, o valor exato de 6 meses pertence simultaneamente a `"até 6 meses"` e `"6 meses a 1 ano"`. Em `Faixa salarial`, o valor de R\$ 2 mil pertence tanto a `"até R\$ 2 mil"` quanto a `"R\$ 2 mil a R\$ 3 mil"`. |
| `Experiência exigida` (`Nenhuma`) vs. `Aceita primeiro emprego` (`Sim / Não`) | Redundância e risco de contradição | Ambas avaliam a abertura a candidatos sem experiência prévia, permitindo combinações contraditórias (como exigir `"1 a 3 anos"` e marcar `"Sim"` para primeiro emprego, ou exigir `"Nenhuma"` e marcar `"Não"`). |
| `Como candidatar-se` (`Link, e-mail, WhatsApp, presencial`) | Lacuna condicional crítica | Há campos condicionais para `Link para candidatura`, `E-mail para currículo` e `WhatsApp para candidatura`, mas inexiste campo para endereço, dias e horários quando a opção escolhida é `"presencial"`. |
| `E-mail para currículo` e `WhatsApp para candidatura` | Tipagem frágil | Ambos definidos como `Texto curto` sem validação de e-mail ou máscara telefônica. |
| `Data limite` | Lacuna operacional | Marcado como `Obrigatório: Não`, permitindo publicação de vagas sem prazo de expiração — *(Hipótese)*: na ausência de expiração automática no sistema, essas vagas tendem a permanecer publicadas após o preenchimento da posição. |
| `Autorizo a publicação`, `Nome do responsável`, `Contato para confirmação` | Risco de governança e LGPD | `Autorizo a publicação` é obrigatório, mas não possui texto de termo vinculado nem referência a aviso de privacidade. Simultaneamente, `Nome do responsável` e `Contato para confirmação` são opcionais (`Não`), inviabilizando a verificação de autenticidade da vaga antes da publicação caso o recrutador não os preencha. |

### 2.3 Formulário 3 — Dores das empresas (`Formulário 3 — Dores das empresas.md`)

O Formulário 3 apresenta-se como uma pesquisa curta sobre desafios operacionais de negócios em Barretos, declarando explicitamente que *"Não é uma proposta comercial"* e que as respostas *"serão usadas apenas para identificar oportunidades de melhoria e, se você quiser, entrar em contato"*. Apesar da boa delimitação inicial de propósito, o instrumento mistura pesquisa diagnóstica com captação de contato comercial e contém uma falha grave na lógica de consentimento.

| Referência no Documento | Natureza do Achado | Diagnóstico Rastreado |
| :--- | :--- | :--- |
| `Nome do negócio` e `Seu nome` (obrigatórios) | Barreira à franqueza e minimização | A obrigatoriedade de identificar empresa e respondente impede participação anônima — *(Hipótese)*: isso pode inibir relatos francos sobre temas sensíveis como `controle financeiro`, `rotatividade` ou `cobrança`. |
| `Cargo/função` | Tipagem inadequada para tabulação | Configurado como `Texto curto` (`Dono, gerente, atendente etc.`), enquanto o Formulário 1 adota `Múltipla escolha` em `Relação com o negócio`. |
| `Setor` | Ausência de opções | Definido como `Múltipla escolha` obrigatório, mas sem nenhuma lista de setores no documento. |
| `Principal desafio hoje` | Restrição de escolha única e lacuna de `"outros"` | Permite apenas uma escolha entre oito opções (incluindo `"outros"`), sem campo de texto aberto para especificar o que seria `"outros"`. |
| `Quanto tempo por semana isso consome` | Sobreposição de faixa | `"1 a 3h"` e `"3 a 7h"` sobrepõem o limite exato de 3 horas. |
| `Já usou alguma ferramenta`, `Qual ferramenta usa`, `O que falta na solução atual` | Lógica condicional ausente | Se o respondente selecionar `"nunca usamos"`, os dois campos seguintes não deveriam ser exibidos; se selecionar `"Sim e abandonamos"`, o rótulo `"Qual ferramenta usa"` no tempo presente gera ambiguidade. |
| `Maior dificuldade para vender`, `Maior dificuldade para contratar`, `Onde perde clientes` | Sobreposição conceitual e falta de `"outros"` | Repetem temas de `Principal desafio hoje` (`Atração de clientes`, `contratação`, `atendimento`). Em `Onde perde clientes`, as opções `"falta de retorno"` e `"não responde"` são semanticamente quase idênticas. As opções `"outros"` em vendas e contratação não possuem campo descritivo. Falta opção `"Não se aplica"` (por exemplo, para negócios com `Tamanho da equipe` igual a `1` que não contratam). |
| `Aceita uma conversa de 15 minutos`, `Melhor dia e horário`, `WhatsApp ou e-mail`, `Autorizo contato` | Contradição crítica de lógica e LGPD | `Autorizo contato` é `Obrigatório: Sim`, mesmo quando o participante responde `"Não"` em `Aceita uma conversa de 15 minutos`. Isso força o respondente a autorizar contato contra a própria resposta anterior ou o impede de enviar o formulário. Além disso, `WhatsApp ou e-mail` mistura dois tipos de dado e indica obrigatoriedade apenas para `"se aceitar conversa"`, deixando indefinido o caso `"Talvez"`. |
| Ausência de aviso de privacidade | Lacuna LGPD | Não há campo de `Ciência do aviso de privacidade`, nem informação sobre prazo de guarda, responsável pelo tratamento ou canal de exclusão das respostas. |

### 2.4 Termo de Autorização (`autorizacao_modelo.md`)

O quarto arquivo consiste em um único parágrafo entre aspas:

> "Autorizo a divulgação das informações enviadas no Mapa Comercial de Barretos, desde que sejam públicas e relacionadas ao negócio. Entendo que os dados poderão ser revisados, corrigidos ou removidos mediante solicitação."

Embora conciso e de leitura acessível, o modelo não atende às necessidades jurídicas e operacionais dos quatro instrumentos em conjunto. Primeiro, refere-se exclusivamente ao `"Mapa Comercial de Barretos"`, deixando descobertos o **Mapa de Trabalho** e a pesquisa **Dores das empresas**. Segundo, entra em conflito redacional e de conteúdo com o próprio **Formulário 1**, que já traz um parágrafo mais detalhado ao final citando o `"Guia Comercial de Barretos"`, declaração de veracidade, poderes de representação e menção ao aviso de privacidade. Terceiro, o termo modelo não separa coleta, armazenamento interno e publicação, não identifica quem é o controlador nem informa o canal para solicitar revisão, correção ou remoção. Quarto, a ressalva `"desde que sejam públicas"` cria insegurança prática: um estabelecimento recém-cadastrado pode estar fornecendo informações que ainda não estão disponíveis publicamente ou incluir contatos pessoais do proprietário sem perceber a distinção.

---

## 3. Análise Integrada e Consistência entre Instrumentos

Quando examinados como um ecossistema único de coleta presencial em Barretos, os quatro documentos demonstram falta de padronização terminológica, ausência de chaves de relacionamento entre bases e desalinhamento entre os mecanismos de autorização. Caso um mesmo entrevistador aplique mais de um formulário ao mesmo empresário durante uma visita, a experiência será marcada por repetições desnecessárias e perguntas incompatíveis.

| Dimensão Comparada | Formulário 1 — Mapa Comercial | Formulário 2 — Mapa de Trabalho | Formulário 3 — Dores das empresas | Termo de Autorização (`autorizacao_modelo.md`) |
| :--- | :--- | :--- | :--- | :--- |
| Identificação da empresa | `Nome do negócio` (obrigatório) | `Nome da empresa` (obrigatório) | `Nome do negócio` (obrigatório) | Cita `"Mapa Comercial de Barretos"` sem identificar campo |
| Classificação de atividade | `Categoria principal` e `Categoria secundaria` (listas ausentes) | `Área` (`Comércio, saúde, indústria, TI, administração etc.`) | `Setor` (lista ausente) | Não aplicável |
| Localização em Barretos | `Bairro` (condicional) e `Endereço` (condicional) | `Bairro ou região` (obrigatório) | Não coleta localização | Não aplicável |
| Identificação do respondente | `Nome de quem enviou` e `Relação com o negócio` (fechada) | `Nome do responsável` (opcional) | `Seu nome` e `Cargo/função` (aberta) | Não identifica declarante nem vínculo |
| Canal de retorno/confirmação | `Canal de contato` + `E-mail ou WhatsApp de contato` (obrigatórios) | `Contato para confirmação` (opcional) | `WhatsApp ou e-mail` (condicional) | Não informa canal de contato |
| Mecanismo de autorização | 3 caixas + ciência de privacidade + cláusula longa de `"Guia Comercial"` | 1 caixa genérica (`Autorizo a publicação`) | 1 caixa contraditória (`Autorizo contato` sempre obrigatória) | Texto curto restrito à divulgação no `"Mapa Comercial"` |

A principal quebra de integração reside na **ausência de um identificador único da empresa** (como CNPJ ou código interno de cadastro) que conecte o estabelecimento no Mapa Comercial às suas vagas no Mapa de Trabalho e ao diagnóstico em Dores das Empresas. Depender apenas de `Nome do negócio` ou `Nome da empresa` em texto livre inviabiliza o cruzamento automático em sistemas, pois variações entre razão social, nome fantasia e abreviações impedem a reconciliação confiável dos registros.

Da mesma forma, a taxonomia setorial muda de nome e de granularidade em cada formulário (`Categoria principal` no Formulário 1, `Área` no Formulário 2 e `Setor` no Formulário 3). Sem uma tabela de referência compartilhada, análises cruzadas — como identificar quais setores concentram mais vagas abertas ou maiores gargalos de contratação — exigirão tratamento manual posterior.

---

## 4. Falhas, Redundâncias e Informações Ausentes

A consolidação dos achados permite agrupar os problemas em três blocos objetivos: falhas lógicas e estruturais que comprometem a validade da coleta, redundâncias que aumentam o tempo de entrevista sem agregar valor e informações ausentes sem as quais os formulários não podem ser configurados em sistema ou aplicados em campo.

### 4.1 Falhas Lógicas e Estruturais

1.  **Obrigatoriedade contraditória de consentimento**: no Formulário 3, `Autorizo contato` é obrigatório mesmo para quem responde `"Não"` em `Aceita uma conversa de 15 minutos`.
2.  **Inversão de dependência entre campos**: no Formulário 1, `E-mail ou WhatsApp de contato` pede correspondência com uma escolha feita oito campos depois (`Canal de contato`).
3.  **Sinalização inconsistente de obrigatoriedade**: o Formulário 1 promete marcação com `*`, mas não a utiliza na tabela; os Formulários 2 e 3 sequer informam ao respondente como identificar campos obrigatórios.
4.  **Faixas numéricas com fronteiras ambíguas**: no Formulário 2, `Experiência exigida` (`"até 6 meses"` e `"6 meses a 1 ano"`) e `Faixa salarial` (`"até R\$ 2 mil"` e `"R\$ 2 mil a R\$ 3 mil"`) repetem o valor limite; no Formulário 3, `Quanto tempo por semana isso consome` repete `"3h"` em `"1 a 3h"` e `"3 a 7h"`.
5.  **Campos de validação opcionais em fluxo com revisão**: no Formulário 2, `Nome do responsável` e `Contato para confirmação` são opcionais, embora o texto inicial garanta que as informações serão revisadas antes da publicação.

### 4.2 Redundâncias Intra e Interformulários

1.  **Duplicação literal**: `É acessível para cadeirantes` aparece duas vezes seguidas no Formulário 1, com escalas diferentes (`Sim / Parcialmente / Não / Não informado` vs. `Sim / Não / Não informado`).
2.  **Sobreposição de descrições de oferta**: no Formulário 1, `Descrição curta`, `O que sua empresa oferece?`, `Principais produtos`, `Principais serviços` e `Marcas ou linhas de produtos trabalhadas` solicitam conteúdos altamente redundantes em cinco campos separados.
3.  **Multiplicidade de autorizações**: no Formulário 1, coexistem `Autorizo a publicação`, `Autorizo a publicação das informações comerciais`, o texto citado ao final do arquivo e o arquivo separado `autorizacao_modelo.md`.
4.  **Duplicação conceitual em recrutamento e dores**: no Formulário 2, `Experiência exigida = Nenhuma` sobrepõe-se a `Aceita primeiro emprego`; no Formulário 3, `"falta de retorno"` e `"não responde"` em `Onde perde clientes` medem praticamente o mesmo sintoma, enquanto `Principal desafio hoje` sobrepõe-se a `Maior dificuldade para vender` e `Maior dificuldade para contratar`.

### 4.3 Informações Ausentes (Lacunas de Especificação)

1.  **Listas de opções não documentadas**: faltam as listas completas de `Categoria principal` e `Categoria secundaria` (Formulário 1), `Bairro` e `Bairros atendidos` (Formulário 1), `Área`, `Bairro ou região`, `Faixa salarial` e `Benefícios` (Formulário 2 — atualmente com `"etc."`), e `Setor` (Formulário 3).
2.  **Campos condicionais faltantes**: ausência de campo para endereço/horário quando `Como candidatar-se` = `"presencial"` (Formulário 2) e ausência de campo `"Qual?"` para opções `"outros"` no Formulário 3.
3.  **Regras de validação e formato**: nenhum dos formulários especifica máscara para telefone/WhatsApp, validação de formato de e-mail, padrão para `@usuario` do Instagram ou limites de arquivo (extensão e tamanho em MB) para `Foto ou logo`.
4.  **Textos legais e canais de atendimento**: ausência do texto ou URL real do aviso de privacidade citado no Formulário 1, ausência total de aviso nos Formulários 2 e 3, e ausência do canal específico para solicitação de correção ou exclusão em todos os instrumentos.

---

## 5. Avaliação de UX e Facilidade de Preenchimento

Como a aplicação ocorrerá de forma **presencial em Barretos**, a arquitetura dos formulários precisa respeitar o tempo reduzido do comerciante no balcão ou do responsável pela empresa, evitando fadiga, idas e vindas na leitura e dúvidas de interpretação. Sob essa ótica, os instrumentos atuais impõem atrito evitável.

No **Formulário 1**, a extensão de 37 campos — somada a quatro campos de `Parágrafo` livre sobre produtos, serviços e marcas e mais um de `Descrição curta` — torna o preenchimento longo e repetitivo *(Hipótese: em abordagem presencial de balcão, essa extensão tende a elevar o abandono ou gerar respostas curtas e incompletas nos blocos finais)*. Além disso, a ordem dos blocos contraria o fluxo natural de uma entrevista: o respondente precisa informar contatos e autorizar publicação antes de detalhar o que a empresa oferece, e só no 32º campo informa se trata-se de `Novo cadastro`, `Atualização` ou `Correção de informação`. Em uma atualização cadastral rápida, essa inversão gera desperdício de tempo.

No **Formulário 2**, a experiência é mais fluida, porém o entrevistador ou recrutador encontrará indefinições nas listas marcadas com `"etc."`, dúvida sobre o que significa `"plano"` em `Benefícios` e ausência de instrução caso a vaga receba currículos presencialmente. Para vagas remotas, a obrigatoriedade de `Bairro ou região` também cria um impasse de preenchimento.

No **Formulário 3**, o maior problema de UX é a frustração no encerramento: após ler na introdução que responderá sobre contato *"se você quiser"*, o participante que recusa a conversa de 15 minutos é bloqueado pela obrigatoriedade de marcar `Autorizo contato`. Além disso, em uma abordagem presencial rápida, exigir simultaneamente `Como resolve isso hoje` (parágrafo obrigatório) e campos abertos de ferramentas e faltas aumenta o esforço de digitação ou anotação em campo.

---

## 6. Auditoria de Dados, Privacidade e LGPD

A análise de qualidade de dados e proteção de dados pessoais avalia dois eixos complementares: a prontidão estrutural para importação em banco de dados e a aderência aos princípios da LGPD (finalidade, adequação, necessidade/minimização, transparência, livre consentimento e segurança).

### 6.1 Qualidade de Dados para Sistemas e Importação

Os formulários misturam tipos de dados incompatíveis com importação limpa e automatizada. Campos combinados como `E-mail ou WhatsApp de contato` (Formulário 1) e `WhatsApp ou e-mail` (Formulário 3) impedem validações individuais de sintaxe e exigem tratamento posterior antes de qualquer disparo ou integração com CRM. O campo `Horário de funcionamento` em texto livre impede filtros automáticos de horário comercial, e a ausência de padronização em `WhatsApp`, `Telefone`, `Instagram` e `Cidades atendidas` tende a gerar registros heterogêneos (com ou sem DDI/DDD, com ou sem link completo, múltiplos valores sem separador padrão). Adicionalmente, a inexistência de uma chave primária ou de vínculo entre os três formulários impede relacionar automaticamente estabelecimento, vagas e diagnóstico de dores.

### 6.2 Conformidade LGPD, Finalidade e Distinção de Tratamentos

Os instrumentos coletam não apenas dados empresariais, mas também **dados pessoais de pessoas naturais** (como `Nome de quem enviou`, `E-mail ou WhatsApp de contato`, `Nome do responsável`, `Contato para confirmação`, `Seu nome`, além de eventuais WhatsApps e e-mails pessoais usados por microempreendedores como contato comercial). Por isso, a LGPD aplica-se integralmente a esses campos pessoais.

A tabela a seguir verifica como os instrumentos tratam a separação jurídica e operacional entre coleta, armazenamento, revisão interna e publicação:

| Etapa do Ciclo de Vida do Dado | Formulário 1 — Mapa Comercial | Formulário 2 — Mapa de Trabalho | Formulário 3 — Dores das empresas | Termo (`autorizacao_modelo.md`) |
| :--- | :--- | :--- | :--- | :--- |
| **Coleta e Finalidade** | Declarada no topo (cadastrar/atualizar para o guia). | Declarada no topo (divulgar vagas). | Declarada no topo (pesquisa de melhorias e eventual contato). | Cita apenas divulgação no Mapa Comercial. |
| **Armazenamento e Retenção** | Mencionado indiretamente em `Ciência do aviso de privacidade` (sem texto/prazo). | **Não mencionado.** | **Não mencionado.** | **Não mencionado.** |
| **Revisão / Uso Interno** | Prevê revisão prévia à publicação; coleta dados do remetente sem explicitar que são internos. | Prevê revisão prévia, mas dados do responsável são opcionais e sem finalidade declarada. | Uso interno para oportunidades de melhoria; não esclarece compartilhamento com terceiros. | Cita possibilidade de revisão mediante solicitação. |
| **Publicação / Divulgação** | Coberta por 2 caixas + cláusula longa + caixa específica de imagem. | Coberta apenas por caixa genérica `Autorizo a publicação`. | Não há publicação prevista, mas falta declaração explícita de sigilo/não publicação. | Cobre divulgação, condicionada ambiguamente a dados `"públicos"`. |

Fica evidente que os instrumentos **não distinguem com clareza** coleta, armazenamento/retenção e publicação. O Formulário 1 ao menos tenta separar a ciência do aviso de privacidade da autorização de publicação e do uso de imagem, mas falha ao não entregar o conteúdo do aviso nem diferenciar visualmente quais contatos irão a público e quais permanecerão restritos à equipe de auditoria e moderação. Nos Formulários 2 e 3, a ausência do aviso de privacidade e a falha do consentimento forçado no Formulário 3 configuram lacunas críticas de conformidade.

---

## 7. Riscos Operacionais e Jurídicos

A aplicação presencial dos instrumentos sem correção prévia expõe o projeto a riscos concretos de retrabalho, baixa adesão e vulnerabilidade regulatória ou reputacional.

| Risco Identificado | Origem Rastreada | Probabilidade / Impacto | Consequência Direta |
| :--- | :--- | :--- | :--- |
| **Publicação de vagas falsas ou sem validação** | Formulário 2 (`Nome do responsável` e `Contato para confirmação` opcionais; ausência de vínculo de empresa). | Alta / Alto | Impossibilidade de checar autenticidade da vaga antes da publicação, expondo candidatos a golpes ou informações incorretas. |
| **Coleta inválida ou viciada de consentimento** | Formulário 3 (`Autorizo contato` obrigatório mesmo para quem responde `"Não"`). | Alta / Alto | Violação ao princípio do consentimento livre e inequívoco da LGPD e abandono do formulário por respondentes insatisfeitos. |
| **Divulgação indevida de imagem ou dados pessoais** | Formulário 1 (`Foto ou logo` sem validação de direitos; ausência de separação entre contato público e privado) e `autorizacao_modelo.md` omisso. | Média / Alto | Questionamentos por uso de logotipos de terceiros, fotos com pessoas identificáveis ou exposição de telefone pessoal do declarante. |
| **Impossibilidade de atender direitos dos titulares** | Todos os formulários (ausência de canal de atendimento especificado e de política de retenção/remoção). | Alta / Médio | Dificuldade operacional e risco jurídico caso um titular solicite exclusão, correção ou revogação de consentimento. |
| **Retrabalho massivo na importação de dados** | Formulários 1, 2 e 3 (ausência de chave de integração, listas `"etc."`, campos de texto livre e sobreposição de faixas). | Alta / Médio | Necessidade de higienização manual linha a linha antes de subir dados para plataforma ou sistema de busca. |
| **Vagas expiradas no ar e baixa qualidade cadastral** | Formulário 2 (`Data limite` opcional) e Formulário 1 (duplicidade de acessibilidade e ordem confusa). | Alta / Médio | Perda de confiança dos usuários do Guia/Mapa por informações desatualizadas ou respostas inconsistentes em acessibilidade. |

---

## 8. Recomendações e Melhorias

As recomendações a seguir dividem-se conforme sua natureza: **Requisitos** representam ajustes indispensáveis antes da ida a campo; **Recomendações** representam otimizações de qualidade, UX e integração sistêmica.

### 8.1 Requisitos Obrigatórios Pré-Campo

1.  **Corrigir a lógica de consentimento do Formulário 3**: tornar `Autorizo contato` condicional (exibido e obrigatório apenas se `Aceita uma conversa de 15 minutos` for `"Sim"` ou `"Talvez"`), ou substituí-lo por declaração explícita de ciência e opt-in positivo.
2.  **Eliminar a duplicidade de acessibilidade no Formulário 1**: remover a segunda ocorrência de `É acessível para cadeirantes` e manter apenas a versão mais completa (`Sim / Parcialmente / Não / Não informado`).
3.  **Tornar obrigatória a identificação do anunciante no Formulário 2**: alterar `Nome do responsável` e `Contato para confirmação` para obrigatórios (com separação entre dado interno de validação e dado público de candidatura).
4.  **Unificar e completar o Termo de Autorização e o Aviso de Privacidade**: substituir o texto genérico de `autorizacao_modelo.md` e as autorizações redundantes do Formulário 1 por um texto-padrão modular que identifique o controlador, distinga coleta/armazenamento/revisão/publicação, inclua declaração de veracidade e poderes de representação, cubra imagem/logo quando aplicável, esclareça confidencialidade no Formulário 3 e informe o canal oficial para exercício de direitos.
5.  **Definir e fechar todas as listas suspensas pendentes**: completar `Categoria principal`, `Categoria secundaria`, `Bairro`, `Área`, `Bairro ou região`, `Faixa salarial`, `Benefícios` e `Setor`, eliminando todo `"etc."` e corrigindo as fronteiras numéricas sobrepostas (`6 meses`, `R\$ 2 mil` e `3h`).
6.  **Padronizar a marcação de obrigatoriedade**: aplicar `*` em todos os campos obrigatórios (ou remover a menção ao `*` do texto introdutório) nos três formulários.

### 8.2 Recomendações de UX, Estrutura e Dados

1.  **Reordenar o Formulário 1 em blocos lógicos**: iniciar com `Tipo de solicitação`, seguido de identificação do negócio, localização/atendimento, contatos públicos, oferta resumida, acessibilidade/serviços, dados internos do declarante e consentimentos.
2.  **Enxugar campos redundantes de oferta no Formulário 1**: consolidar `O que sua empresa oferece?`, `Principais produtos`, `Principais serviços` e `Marcas ou linhas de produtos trabalhadas` em no máximo dois campos bem definidos (por exemplo, `Descrição curta` até 300 caracteres e `Produtos, serviços ou marcas principais` em parágrafo opcional), evitando fadiga presencial.
3.  **Separar campos mistos de contato**: dividir `E-mail ou WhatsApp de contato` (Formulário 1) e `WhatsApp ou e-mail` (Formulário 3) em campos específicos com validação de formato, acionados conforme o `Canal de contato` escolhido previamente.
4.  **Completar regras condicionais**: exigir `Bairro` e `Endereço` quando houver atendimento presencial em estabelecimento físico; incluir `"Híbrido"` na regra de `Bairros atendidos`; adicionar campo condicional de endereço/horário quando `Como candidatar-se` = `"presencial"` no Formulário 2; e adicionar campo `"Qual?"` para respostas `"outros"` no Formulário 3.
5.  **Integrar os instrumentos por chave única**: adicionar campo opcional ou de referência para `CNPJ` ou `ID do estabelecimento` nos três formulários (ou permitir vincular a vaga/pesquisa a um cadastro já existente no Mapa Comercial) e unificar a taxonomia de setor/categoria entre os formulários.
6.  **Substituir `Aceita primeiro emprego` no Formulário 2**: integrar essa informação à lógica de `Experiência exigida` (ou exibir `Aceita primeiro emprego` apenas quando `Experiência exigida` = `"Nenhuma"`).
7.  **Estruturar `Horário de funcionamento` e `Data limite`**: no Formulário 1, avaliar formato padronizado ou instrução clara de preenchimento; no Formulário 2, definir prazo padrão de validade automática caso `Data limite` não seja preenchida.

---

## 9. Proposta de Estrutura Final dos Instrumentos

A proposta abaixo reorganiza os quatro documentos em uma arquitetura limpa, modular e compatível com aplicação presencial e posterior importação em sistema. Itens cujas listas de valores dependem de definição da equipe estão sinalizados entre colchetes como pendências de preenchimento.

### 9.1 Estrutura Proposta — Formulário 1: Mapa Comercial

O formulário passa a operar em seis blocos sequenciais, recompondo os 37 campos originais em 34 campos objetivos (eliminando a duplicidade de acessibilidade, enxugando a redundância de oferta/autorizações, separando os canais internos de WhatsApp e e-mail e incluindo chave opcional de integração), distinguindo explicitamente dados públicos do guia e dados internos de conferência.

*   **Bloco 1 — Tipo de Solicitação e Vínculo**: `Tipo de solicitação*` (`Novo cadastro / Atualização / Correção de informação`); `Nome do negócio*` (texto curto); `CNPJ ou identificador` (texto curto opcional, recomendado para integração).
*   **Bloco 2 — Classificação e Oferta**: `Categoria principal*` (lista fechada a definir, incluindo `"Outro"`); `Outra categoria` (condicional se `"Outro"`); `Categorias secundárias` (caixas de seleção); `Descrição curta` (parágrafo até 300 caracteres); `Principais produtos, serviços ou marcas` (parágrafo único consolidado).
*   **Bloco 3 — Atendimento e Localização**: `Tipo de atendimento*` (`Estabelecimento físico / Atendimento no endereço do cliente / Virtual / Híbrido`); `Possui estabelecimento físico aberto ao público?*` (`Sim / Não`); `Bairro*` (lista fechada de Barretos, condicional obrigatório se físico); `Endereço*` (texto curto, condicional obrigatório se físico aberto ao público); `Link do Google Maps` (URL); `Bairros atendidos` (caixas de seleção, condicional para atendimento no cliente ou híbrido); `Cidades atendidas` (texto curto com instrução de separação por vírgula).
*   **Bloco 4 — Canais Públicos e Operação**: `WhatsApp comercial` (telefone com DDD); `Telefone fixo/comercial` (telefone com DDD); `Instagram` (texto curto com instrução de `@usuario`); `Site` (URL); `Horário de funcionamento` (texto padronizado); `Formas de pagamento` (`Pix / Dinheiro / Cartão de débito / Cartão de crédito / Outros`); `Faz delivery` (`Sim / Não / Não informado`); `Faz agendamento` (`Sim / Não / Não informado`); `Atende solicitações personalizadas?` (`Sim / Não / Não informado`); `É acessível para cadeirantes` (`Sim / Parcialmente / Não / Não informado`); `Foto ou logo` (upload com formato e limite definidos).
*   **Bloco 5 — Identificação Interna do Declarante (Uso Interno)**: `Nome de quem enviou*`; `Relação com o negócio*` (`Proprietário / Funcionário / Representante autorizado / Outro`); `Canal preferencial de contato interno*` (`WhatsApp / E-mail`); `WhatsApp para contato interno*` (condicional se WhatsApp); `E-mail para contato interno*` (condicional se E-mail).
*   **Bloco 6 — Autorização e Privacidade**: `Ciência do aviso de privacidade*` (com link/texto acessível); `Autorizo a publicação das informações comerciais*` (termo unificado); `Autorizo o uso da imagem enviada` (obrigatório apenas se houver upload de `Foto ou logo`).

### 9.2 Estrutura Proposta — Formulário 2: Mapa de Trabalho

O formulário mantém foco ágil em recrutamento, corrigindo as faixas sobrepostas, a lacuna presencial e a governança do anunciante.

*   **Bloco 1 — Empresa e Vaga**: `Nome da empresa*`; `CNPJ ou vínculo com Mapa Comercial` (opcional para cruzamento); `Cargo da vaga*`; `Área*` (lista fechada alinhada ao Mapa Comercial); `Modalidade*` (`Presencial / Híbrido / Remoto`); `Bairro ou região*` (obrigatório se `Presencial` ou `Híbrido`; oculto ou `"Não se aplica"` se `Remoto`); `Tipo de contratação*` (`CLT / Estágio / Jovem aprendiz / Temporário / PJ / Freela / Outro`).
*   **Bloco 2 — Requisitos e Condições**: `Escolaridade mínima*` (`Fundamental / Médio / Técnico / Superior`); `Experiência exigida*` (`Nenhuma (aceita primeiro emprego) / Até 6 meses / Mais de 6 meses a 1 ano / Mais de 1 a 3 anos / Mais de 3 anos`); `Faixa salarial` (`A combinar / Até R\$ 2.000 / De R\$ 2.001 a R\$ 3.000 / [demais faixas sem sobreposição]`); `Benefícios` (lista fechada sem `"etc."`, especificando tipo de plano e separando comissão); `Atividades da vaga` (parágrafo); `Requisitos obrigatórios` (parágrafo); `Diferenciais` (parágrafo).
*   **Bloco 3 — Candidatura e Prazo**: `Como candidatar-se*` (`Link / E-mail / WhatsApp / Presencial`); `Link para candidatura*` (URL, condicional se Link); `E-mail para currículo*` (e-mail, condicional se E-mail); `WhatsApp para candidatura*` (telefone com DDD, condicional se WhatsApp); `Endereço e horário para entrega presencial*` (texto curto, condicional se Presencial); `Data limite` (data, informando regra de expiração padrão caso fique em branco).
*   **Bloco 4 — Responsável e Autorização (Uso Interno + Termo)**: `Nome do responsável*`; `Relação com a empresa*` (`Proprietário / RH / Recrutador / Outro`); `Canal e contato para confirmação*` (WhatsApp ou e-mail separados); `Ciência do aviso de privacidade*`; `Autorizo a publicação da vaga*` (termo específico).

### 9.3 Estrutura Proposta — Formulário 3: Dores das Empresas

O formulário passa a preservar a natureza diagnóstica da pesquisa, eliminando o bloqueio de consentimento e permitindo participação opcionalmente identificada ou anônima (conforme decisão da equipe).

*   **Bloco 1 — Perfil do Negócio**: `Nome do negócio` (obrigatório ou opcional conforme decisão de anonimato); `Setor*` (alinhado à taxonomia do Formulário 1); `Tamanho da equipe*` (`1 / 2 a 5 / 6 a 15 / 16 a 50 / Mais de 50`); `Seu nome` e `Cargo/função` (em lista fechada + `"Outro"`).
*   **Bloco 2 — Diagnóstico Operacional**: `Principal desafio hoje*` (com campo condicional `"Qual?"` se `"Outros"`); `Como resolve isso hoje*` (parágrafo curto ou opções rápidas + texto); `Quanto tempo por semana isso consome*` (`Menos de 1h / De 1h a 3h / Mais de 3h a 7h / Mais de 7h`); `Já usou alguma ferramenta?*` (`Sim e abandonamos / Usamos atualmente / Nunca usamos`); `Qual ferramenta usa ou usou?` (condicional se não marcou `"Nunca usamos"`); `O que falta na solução atual?` (condicional se não marcou `"Nunca usamos"`).
*   **Bloco 3 — Gargalos Específicos (Opcionais)**: `Maior dificuldade para vender` (com `"Não se aplica"` e condicional `"Qual?"` se `"Outros"`); `Maior dificuldade para contratar` (condicional ou com `"Não se aplica"` para equipe de 1 pessoa, e `"Qual?"` se `"Outros"`); `Onde perde clientes` (removendo duplicidade entre `"falta de retorno"` e `"não responde"`).
*   **Bloco 4 — Contato Opcional e Privacidade**: `Aceita uma conversa de 15 minutos?*` (`Sim / Não / Talvez`); `Canal e contato (WhatsApp ou e-mail)*` (condicional obrigatório apenas se `"Sim"` ou `"Talvez"`); `Melhor dia e horário` (condicional se `"Sim"` ou `"Talvez"`); `Autorizo contato para agendamento da conversa*` (condicional obrigatório apenas se `"Sim"` ou `"Talvez"`); `Ciência do aviso de privacidade*` (esclarecendo uso interno e não publicação).

### 9.4 Proposta de Termo de Autorização e Privacidade Unificado

Em substituição ao texto isolado de `autorizacao_modelo.md` e às cláusulas duplicadas do Formulário 1, recomenda-se um **Aviso de Privacidade único do projeto** complementado por cláusulas específicas por instrumento, contemplando: (1) identificação clara do controlador responsável em Barretos; (2) separação explícita entre **coleta/revisão interna**, **armazenamento/prazo de retenção** e **publicação** (aplicável apenas aos Formulários 1 e 2); (3) declaração de veracidade e de autorização para representar a empresa; (4) autorização específica para uso de imagem/logo quando houver envio; (5) garantia de não divulgação pública das respostas do Formulário 3; e (6) canal direto (e-mail ou WhatsApp oficial) para atualização, correção ou remoção dos dados.

---

## 10. Plano de Ação Priorizado

Para viabilizar a aprovação segura antes da aplicação presencial em Barretos, as ações devem ser executadas em três ondas sequenciais, priorizando primeiro os bloqueadores legais e lógicos (P0), depois a qualidade estrutural e de UX (P1) e, por fim, melhorias operacionais pós-piloto (P2).

| Prioridade | Ação | Instrumento(s) | Responsável Sugerido | Critério de Conclusão |
| :--- | :--- | :--- | :--- | :--- |
| **P0 — Bloqueador** | Corrigir `Autorizo contato` para condicional e separar opt-in de contato | Formulário 3 | Produto / Jurídico | Respondente que marca `"Não"` envia o formulário sem erro nem autorização forçada. |
| **P0 — Bloqueador** | Redigir Aviso de Privacidade e unificar Termo de Autorização (coleta, armazenamento, publicação e canal de direitos) | Todos | Jurídico / LGPD | Texto aprovado com controlador, finalidade, retenção e canal de remoção definidos. |
| **P0 — Bloqueador** | Remover duplicidade de `É acessível para cadeirantes` e eliminar autorizações repetidas | Formulário 1 | Produto / Conteúdo | Apenas 1 campo de acessibilidade e 1 fluxo limpo de autorização + imagem + ciência. |
| **P0 — Bloqueador** | Tornar `Nome do responsável` e `Contato para confirmação` obrigatórios e adicionar campo condicional para candidatura presencial | Formulário 2 | Produto / Operação | Nenhuma vaga pode ser submetida sem responsável verificável nem sem endereço quando presencial. |
| **P1 — Alta** | Fechar todas as listas com `"etc."` ou ausentes (`Categoria`, `Bairro`, `Área`, `Faixa salarial`, `Benefícios`, `Setor`) e corrigir sobreposição de faixas numéricas | Formulários 1, 2 e 3 | Operação / Dados | Todas as opções padronizadas em taxonomia única e intervalos mutuamente exclusivos. |
| **P1 — Alta** | Reordenar blocos do Formulário 1, enxugar campos redundantes de oferta e separar campos mistos de WhatsApp/e-mail | Formulários 1 e 3 | UX / Produto | Fluxo sequencial testado com redução de atrito e validação de formato por campo. |
| **P1 — Alta** | Incluir chave de integração (`CNPJ` ou ID) e padronizar sinalização `*` nos textos introdutórios | Formulários 1, 2 e 3 | Dados / Engenharia | Registros dos três formulários relacionáveis sem ambiguidade na importação. |
| **P2 — Média** | Definir regra automática de expiração de vagas sem `Data limite` e estruturar `Horário de funcionamento` | Formulários 1 e 2 | Produto / Engenharia | Regra de validade publicada e campos prontos para filtros de sistema. |

---

## 11. Pendências que Exigem Decisão Humana

A auditoria identificou decisões de negócio, governança e operação que não constam nos documentos e **não devem ser presumidas tecnicamente**, exigindo deliberação expressa da equipe responsável antes da publicação final dos formulários:

1.  **Nomenclatura oficial da iniciativa**: definir se o projeto será denominado oficialmente **"Mapa Comercial de Barretos"** (conforme `autorizacao_modelo.md`) ou **"Guia Comercial de Barretos"** (conforme cláusula final do Formulário 1).
2.  **Identificação do controlador e canal de direitos (LGPD)**: definir qual pessoa jurídica ou órgão figurará como controlador dos dados e qual e-mail ou WhatsApp oficial receberá pedidos de correção, revisão ou exclusão.
3.  **Política de retenção e expiração**: decidir por quanto tempo os dados serão armazenados em caso de reprovação na revisão prévia, qual o prazo padrão de validade de uma vaga sem `Data limite` no Formulário 2 e por quanto tempo respostas da pesquisa de dores serão mantidas.
4.  **Taxonomia oficial e lista geográfica de Barretos**: aprovar a lista fechada de categorias/setores (unificada ou mapeada entre os três formulários), a lista oficial de bairros/regiões de Barretos e as faixas salariais e benefícios aceitos no Formulário 2.
5.  **Chave de integração cadastral**: decidir se o `CNPJ` será solicitado (como opcional ou obrigatório) para vincular empresa, vagas e diagnóstico, ou se o sistema utilizará outro identificador único.
6.  **Anonimato na pesquisa de dores (Formulário 3)**: decidir se `Nome do negócio` e `Seu nome` permanecerão obrigatórios (priorizando vinculação ao cadastro) ou se passarão a opcionais para estimular respostas mais francas sobre dificuldades internas.
7.  **Critério de visibilidade pública dos contatos no Formulário 1**: definir se `WhatsApp`, `Telefone`, `Instagram` e `Site` serão integralmente públicos e confirmar que `Nome de quem enviou` e o contato do remetente permanecerão estritamente internos.
8.  **Regras técnicas de upload**: definir extensões aceitas, tamanho máximo e política de moderação para `Foto ou logo` no Formulário 1.
