# Guia Comercial de Barretos — MVP estático

## Abrir
1. Extraia o ZIP.
2. Abra `index.html` no Chrome, Edge ou Firefox.
3. Para importar CSV, mantenha conexão com a internet (Papa Parse e Zod são carregados por CDN).

## O que já funciona
- Busca por nome, descrição, categoria e bairro.
- Filtros por categoria e bairro, combináveis.
- Cards e modal de detalhes.
- Exibição da fonte, status e data de verificação.
- Link de solicitação de alteração/remoção nos cards, detalhes e rodapé.
- Importação CSV com Papa Parse e validação Zod.
- Persistência local dos registros importados via localStorage.
- Exportação dos registros validados em JSON.
- Modo de demonstração com empresas inteiramente fictícias, desativado por padrão.

## Importante: importação não é publicação
Este MVP é um protótipo estático sem backend. O CSV importado fica somente no navegador/dispositivo atual. Para publicar os registros para todos os visitantes, revise os dados, exporte o JSON e incorpore-os ao repositório/site antes de fazer novo deploy. Não use o localStorage como banco de dados público.

## Modelo CSV
O arquivo `modelo-negocios.csv` contém os cabeçalhos esperados. Campos obrigatórios:
- `id`: slug único
- `nome`
- `categoriaPrincipal`
- `bairro`
- `dataVerificacao`
- `createdAt`
- `updatedAt`
- `fonteDaInformacao` (recomendado/obrigatório na curadoria operacional)

Enums:
- `faixaPreco`: `$`, `$$`, `$$$`, `$$$$`
- `statusVerificacao`: `verified`, `unverified`, `needs_review`, `inactive`

Datas no formato `AAAA-MM-DD`. URLs devem ser URLs completas (`https://...`). Use `;` ou `,` conforme a exportação CSV; Papa Parse detecta delimitadores comuns.

## Privacidade e curadoria
Exiba somente dados comerciais necessários e pertinentes. Não inclua CPF, endereço residencial, contatos pessoais ou informações sensíveis. A disponibilidade pública de uma informação não elimina a necessidade de avaliar finalidade, necessidade e base legal sob a LGPD. O canal de contato configurado é `contato@israelreispereira.com.br`.

## Hospedar
É possível publicar `index.html` e `modelo-negocios.csv` em qualquer hospedagem estática, inclusive Cloudflare Pages. Para este protótipo não há build: a pasta contém os arquivos que devem ser publicados. Para evoluir para Astro, migre o layout e os componentes para `src/`, mantendo a estrutura de dados e as regras de curadoria.
