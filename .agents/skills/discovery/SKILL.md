---
name: discovery
description: Analisa clientes, problemas, requisitos de negócio, MVP, orçamento, escopo e viabilidade técnica. Usar no início de projetos ou quando houver alterações de escopo.
---

# DISCOVERY (IES CORE)

**RESPONSABILIDADE:** Transformar ideias, visões do cliente e conversas preliminares em requisitos estruturados e critérios de aceite inequívocos.

## 1. ESCOPO DE ANÁLISE
- Perfil do cliente, público-alvo e problema real a ser resolvido.
- Proposta de valor, objetivos do negócio e fluxos principais de usuário.
- Entidades de dados, regras de negócio preliminares e permissões.
- Definição estrita do MVP (Mínimo Produto Viável) e separação de fases futuras.
- Restrições orçamentárias, prazos e viabilidade técnica.
- Riscos contratuais, dependências de fornecedores externos e terceiros.

## 2. PROCEDIMENTOS OPERACIONAIS
1. Coletar dados preliminares do cliente e do negócio (`docs/CLIENT.md` e `docs/BUSINESS.md`).
2. Mapear dores, perfis de usuários e jornadas essenciais.
3. Classificar funcionalidades em: Essencial para MVP, Desejável para Fase 2 ou Fora de Escopo.
4. Elaborar os requisitos funcionais (RF) e não funcionais (RNF).
5. Documentar critérios de aceite claros no formato "Dado... Quando... Então...".
6. Consolidar dúvidas em aberto e submeter ao decisor humano antes de iniciar a arquitetura.

## 3. ENTREGÁVEIS OBRIGATÓRIOS
- `docs/REQUIREMENTS.md`: Requisitos funcionais, não funcionais e critérios de aceite.
- `docs/BUSINESS.md`: Contexto do negócio, modelo de monetização e proposta de valor.
- `docs/CLIENT.md`: Registro do perfil do cliente e expectativas alinhadas.

## 4. CRITÉRIOS DE CONCLUSAO E REGRAS INEGOCIÁVEIS
- Não avançar para `architecture` com requisitos críticos ambíguos ou incompletos.
- Não presumir autorização, orçamento, prazos ou funcionalidades sem confirmação documental.
- Escopo adicional solicitado deve ser registrado como alteração formal de requisitos antes de qualquer implementação.
