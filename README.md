# Guia Comercial de Barretos (v1)

Diretório comercial e de serviços locais para **Barretos-SP**, construído com **Astro** sob a governança do **IES Core / IES Studio** e publicado em modo estático na **Cloudflare Workers Assets** (`guiabarretos.israelreispereira.com.br`).

---

## Auditoria Breve do Estado Atual

| Dimensão | Situação Atual | Observação / Próximo Passo |
|---|---|---|
| **Arquitetura v1** | Astro (`output: 'static'`) + Cloudflare Workers Assets | Custo R$ 0,00; pronto para deploy em subdomínio dedicado. |
| **Visual / UX** | Tema `IES Studio` (Studio Dark OKLCH), header fixo, ícones SVG, botão ir ao topo | Falta adicionar alternador Claro/Escuro/Sistema e expandir para as 3 abas (Empresas/Autônomos, Eventos, Empregos) + páginas individuais. |
| **Dados e Curadoria** | `scripts/filtrar_dados_abertos.py` e `scripts/importar_curadoria.py` | **Ponto de atenção:** `src/data/empresas.json` está com ~5,4 MB (base completa importada); para produção/Lighthouse, manter apenas a amostra curada (20–50 estabelecimentos autorizados) e adicionar contramedidas de qualidade no importador. |
| **SEO Técnico** | Meta description básica em `index.astro` e `privacidade.astro` | Pendente implementar `robots.txt`, `sitemap`, `SEO.astro` (Open Graph/canonical/JSON-LD `LocalBusiness`), páginas individuais `/negocios/[slug]` e `llms.txt`. |
| **Validação (Portão 1)** | `pnpm check`, `pnpm test:run`, `pnpm build`, `verify-build.mjs`, `check-secrets.mjs` | Aprovado nos testes mecânicos (`business-schema.test.ts`). |

---

## Comandos Principais

```bash
pnpm dev          # Servidor local (http://localhost:4321)
pnpm check        # Verificação TypeScript / Astro
pnpm test:run     # Testes unitários (Vitest)
pnpm build        # Build estático em dist/
pnpm validate     # Portão 1 completo (check + test + build + verify-build + check-secrets)
```

## Scripts de Curadoria (Python)

```bash
# Filtrar estabelecimentos ativos de Barretos (COD_MUN=6209) dos Dados Abertos em streaming
python scripts/filtrar_dados_abertos.py

# Importar CSV curado ou blocos de texto para src/data/empresas.json
python scripts/importar_curadoria.py --csv caminho/para/curados.csv
python scripts/importar_curadoria.py --md docs/anotacoes/modelo_de_como_copiei_dados_da_empresa.md
```
