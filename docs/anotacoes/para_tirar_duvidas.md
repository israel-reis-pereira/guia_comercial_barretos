# PROTOCOLO DE DÚVIDAS, PESQUISA E DECISÕES — GUIA COMERCIAL

**Projeto prioritário:** `projeto_em_desenvolvimento\guia_negocio_barretos`

## 1. REGISTRO OBRIGATÓRIO DE DÚVIDAS
Sempre que surgir qualquer dúvida, incerteza, requisito ambíguo, conflito ou decisão que dependa do usuário:
- Não presuma respostas nem implemente decisões relevantes por conta própria.
- Registre todas as dúvidas em um único arquivo `.md` dentro de `projeto_em_desenvolvimento\guia_negocio_barretos\docs\anotacoes\`.
- Organize por assunto, evitando duplicações. Identifique origem, contexto, impacto e decisão pendente.
- Atualize os registros conforme as decisões forem tomadas.

## 2. CONTEXTO ANTES DE PERGUNTAR
Para dúvidas técnicas (arquitetura, estrutura, código, banco de dados, integrações, segurança, funcionamento etc.), apresente primeiro um contexto breve e compreensível, preferencialmente até 2.000 caracteres. Ultrapasse esse limite somente quando necessário para explicar corretamente todas as tarefas e consequências.

Explique o problema, sua origem, finalidade, impacto no projeto e o que precisa ser decidido. Não faça perguntas técnicas sem explicar o significado.

## 3. PESQUISA ORIENTADA
Quando uma dúvida exigir investigação externa:
- Crie um prompt de pesquisa pronto para copiar e utilizar.
- Priorize documentação e fontes oficiais, atualizadas e primárias.
- Inclua links, critérios de comparação, versão/tecnologia e perguntas que a pesquisa precisa responder.
- Diferencie fatos confirmados, hipóteses e recomendações.
- Consulte `docs\anotacoes\metodo_pesquisa.md` para conhecer as ferramentas e fontes que utilizo. Eu mesmo realizarei as pesquisas; não as execute em meu nome.

## 4. ALTERNATIVAS E APROVAÇÃO
Quando houver mais de uma solução viável, apresente alternativas, vantagens, desvantagens, riscos, custos e impactos na manutenção. Recomende uma opção com justificativa, mas aguarde minha aprovação quando a decisão alterar arquitetura, dependências, dados, segurança ou comportamento do sistema.

## 5. CÓDIGO E DOCUMENTAÇÃO
Adicione comentários breves em português brasileiro nas funções e nos blocos relevantes, explicando o propósito e o fluxo dos dados: de onde vêm, como são tratados e para onde vão. Evite comentários óbvios ou excessivos.

## 6. CONTROLE E PRESERVAÇÃO
Não interrompa tarefas por dúvidas secundárias que não comprometam a execução: registre-as e prossiga com segurança. Não invente requisitos, duplique documentação ou modifique arquivos adequados sem necessidade. Registre decisões, alterações e pendências. Priorize simplicidade, segurança, acessibilidade, qualidade e facilidade de manutenção.

## 7. HISTÓRICO E CONTINUIDADE DAS DECISÕES
Mantenha todas as dúvidas em um único arquivo `projeto_em_desenvolvimento\guia_negocio_barretos\docs\anotacoes\duvidas_e_decisoes_v1.md`. Acrescente novas pendências ao final do arquivo, sem apagar ou sobrescrever registros anteriores. Organize-as por assunto, com identificação e status (pendente ou resolvida). Após minha aprovação, registre a decisão no próprio histórico, ao final da respectiva pendência, incluindo justificativa quando relevante. Consulte os registros anteriores nas próximas etapas para respeitar decisões tomadas, evitar perguntas repetidas e manter a continuidade do projeto.

**REGRA PRINCIPAL:** quando não houver informação suficiente para uma decisão segura, documente, explique, apresente alternativas e solicite minha aprovação antes de implementar.