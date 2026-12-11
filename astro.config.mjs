import { defineConfig } from 'astro/config';

/**
 * Configuração do Guia Comercial de Barretos (v1 estática).
 * Publicado em subdomínio dedicado na Cloudflare Workers Assets.
 */
export default defineConfig({
  site: 'https://guiabarretos.israelreispereira.com.br',
  output: 'static',
});
