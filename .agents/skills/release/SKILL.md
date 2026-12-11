---
name: release
description: Prepara homologação, promoção de código, publicação em produção, virada de tráfego, testes de fumaça pós-deploy e entrega ao cliente.
---

# RELEASE (IES CORE)

**RESPONSABILIDADE:** Executar o processo de promoção de código para produção com segurança, sem indisponibilidade e sob autorização expressa do decisor humano.

## 1. ESCOPO DE ATUAÇÃO E FRONTEIRAS
- `release` é responsável pela **promoção e publicação de versões**:
  - Validação de branch e integridade do repositório Git.
  - Auditoria das variáveis de ambiente de produção antes do deploy.
  - Execução dos builds de produção e salvaguardas mecânicas.
  - Virada de tráfego (zero-downtime cutover / blue-green / atomic deployments).
  - Execução de testes de fumaça (*smoke tests*) em produção.
  - Atualização do diário de versões em `CHANGELOG.md`.
  - Entrega formal das credenciais de acesso ao cliente por canal seguro.

## 2. PROCEDIMENTOS EM TRÊS FASES

### FASE 1: PRÉ-PUBLICAÇÃO
1. **Aprovação Humana Formal:** Confirmar autorização irrevogável por escrito do desenvolvedor solo e do cliente.
2. **Auditoria de Portões:** Verificar se a entrega passou pelos Portões 1 e 2 com status `PASS` em `records/VALIDATIONS.md`.
3. **Segurança de Variáveis:** Garantir que nenhuma variável de staging ou segredo de teste vaze para o ambiente de produção.
4. **Plano de Rollback:** Ter estratégia imediata de reversão documentada caso ocorra anomalia crítica no deploy.
5. **Garantia de Backup:** Confirmar a existência de snapshot ou backup de banco e storage imediatamente anterior à publicação.

### FASE 2: PUBLICAÇÃO
1. Disparar a esteira de publicação controlada.
2. Monitorar os logs de compilação em tempo real.
3. Verificar a geração bem-sucedida de todos os assets e rotas estáticas.
4. Efetuar a virada de tráfego para a nova versão.

### FASE 3: PÓS-PUBLICAÇÃO (SMOKE TESTS)
1. Acessar a aplicação no domínio de produção final.
2. Testar os fluxos críticos: formulários de contato, busca, navegação mobile, links canônicos e tags de compartilhamento social.
3. Inspecionar logs de execução do servidor / edge functions à procura de erros 5xx ou 404.
4. Atualizar o `CHANGELOG.md` com a tag de versão, data, alterações e hashes de commit.
5. Entregar as credenciais finais ao cliente exclusivamente através de canais criptografados de comunicação.

## 3. ENTREGÁVEIS OBRIGATÓRIOS
- `CHANGELOG.md` atualizado com a nova versão lançada e descrição das mudanças.
- Registro da publicação em `records/VALIDATIONS.md` com os resultados dos testes de fumaça.

## 4. CRITÉRIOS DE CONCLUSÃO E REGRAS INEGOCIÁVEIS
- **NUNCA publicar em produção sem aprovação humana explícita e inequívoca.**
- A ocorrência de qualquer falha nos testes de fumaça pós-deploy exige a ativação imediata do plano de rollback.
