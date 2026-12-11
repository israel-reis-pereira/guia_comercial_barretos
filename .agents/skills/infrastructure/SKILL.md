---
name: infrastructure
description: Planeja provisionamento, servidores, domínio, DNS base, certificados SSL, bancos de dados, armazenamento e rotinas de backup. Usar na preparação ou alteração de ambientes.
---

# INFRASTRUCTURE (IES CORE)

**RESPONSABILIDADE:** Provisionar, configurar e manter os ambientes de computação e sustentação estática operacionais e protegidos.

## 1. ESCOPO DE ANÁLISE
- Ambientes de execução: local, homologação (staging) e produção.
- Provedores de hospedagem e computação (Vercel, Cloudflare Pages, Netlify, VPS ou Bare Metal).
- Domínio e DNS base: zonas de DNS, registros A, CNAME, TXT e roteamento de tráfego.
- Certificados SSL/TLS: emissão, renovação automática e imposição de HTTPS (HSTS).
- Bancos de dados e persistência: provisionamento de banco relacional, documental ou armazenamento de objetos (S3 / R2).
- Armazenamento de assets e redes de distribuição de conteúdo (CDN).
- Políticas de backup: frequência, retenção, destino externo e testes de restauração periódicos.
- Inventário de custos operacionais e limites de consumo dos serviços em nuvem.

## 2. PROCEDIMENTOS OPERACIONAIS
1. Levantar requisitos de capacidade e volumetria do projeto (`docs/ARCHITECTURE.md`).
2. Configurar os ambientes isolados com variáveis de ambiente dedicadas.
3. Provisionar os recursos de rede, DNS e certificados de segurança.
4. Estabelecer rotinas automatizadas de backup e documentar o procedimento de recuperação de desastres.
5. Manter inventário atualizado de serviços contratados e seus respectivos vencimentos.

## 3. ENTREGÁVEIS OBRIGATÓRIOS
- `docs/INFRASTRUCTURE.md`: Inventário detalhado de ambientes, provedores, DNS, SSL, armazenamento e rotinas de backup.
- Plano de Recuperação de Desastres (DRP) com passo a passo auditado para restauração de backups.

## 4. FRONTEIRA COM A ESPECIALIDADE RELEASE
- `infrastructure` é responsável pelo **provisionamento estático e sustentação contínua** (servidores, redes, bancos e rotinas periódicas de backup).
- `release` é responsável pelo **processo de promoção de código** (checagem de variáveis pós-build, execução de testes de fumaça, virada de chave do tráfego e verificação de integridade pós-deploy).

## 5. CRITÉRIOS DE SEGURANÇA E REGRAS INEGOCIÁVEIS
- **NUNCA** registrar senhas, tokens de API, strings de conexão ou chaves privadas em arquivos Markdown ou versionados no Git.
- Todos os segredos devem residir exclusivamente em gerenciadores de segredos seguros ou variáveis de ambiente locais protegidas (`.env` listado no `.gitignore`).
- Validada pela especialidade `security-compliance` antes de homologação de qualquer infraestrutura.
