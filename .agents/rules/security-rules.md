# DIRETRIZES DE SEGURANÇA E COMPLIANCE (IES CORE)

Regras fundamentais de segurança da informação e proteção de dados pessoais aplicadas a todos os projetos do **Israel Engineering System (IES)**:

## 1. Proibição Absoluta de Segredos Versionados
- **Zero Hardcoded Secrets:** É terminantemente proibido registrar chaves de API, senhas, tokens de autenticação, segredos JWT ou strings de conexão de banco de dados em arquivos de código, arquivos Markdown (`.md`), JSONs ou repositórios Git.
- Todos os segredos devem ser injetados exclusivamente através de variáveis de ambiente do sistema ou gerenciadores de segredos seguros (`.env` local estritamente ignorado no `.gitignore`).
- Um arquivo de modelo `.env.example` deve conter apenas os nomes das chaves e valores fictícios de exemplo.

## 2. Princípio da Minimização e Base Legal na Coleta de Dados (LGPD)
- Nenhum dado pessoal (nome, email, telefone, documento, IP, localização) deve ser coletado sem que haja uma finalidade legítima e uma base legal expressa (Art. 7º da LGPD).
- Formulários devem coletar exclusivamente os campos indispensáveis para a prestação do serviço pretendido.
- Em caso de cookies ou rastreamento analítico/marketing, o banner de consentimento deve respeitar a escolha do usuário antes do disparo de qualquer tag de terceiros (Google Consent Mode v2).

## 3. Sanitização e Defesa em Profundidade
- Todo dado proveniente do cliente (parâmetros de URL, formulários, corpos de requisição HTTP) deve ser considerado hostil e validado rigorosamente por schemas Zod antes de qualquer processamento ou persistência.
- Saídas no DOM devem utilizar escape automático do framework para impedir injeção de script malicioso (Cross-Site Scripting - XSS).
- Links externos devem utilizar obrigatoriamente os atributos `target="_blank"` e `rel="noopener noreferrer"`.

## 4. Política de Parada em Incidentes de Segurança
- Caso seja detectada a exposição inadvertida de qualquer credencial em commit ou arquivo público, o agente deve interromper o fluxo imediatamente, alertar o decisor humano e proceder com a invalidação/revogação da credencial exposta.
