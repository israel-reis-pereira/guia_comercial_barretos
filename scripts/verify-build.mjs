/**
 * verify-build.mjs — IES Core Build Safeguard
 * 
 * Verifica se a compilação gerou um site estático válido e utilizável.
 * O exit code 0 não é suficiente: erros silenciosos podem gerar páginas
 * renderizadas como strings "[object Object]" ou favicons corrompidos.
 */
import { readdir, readFile, stat } from 'node:fs/promises';
import { join } from 'node:path';

const ROOT = process.cwd();

/** Tamanho mínimo plausível para binários e favicons gerados (bytes) */
const REQUIRED_ASSETS = {
  'favicon.svg': 150,
  'favicon.ico': 500,
  'favicon-32x32.png': 150,
  'apple-touch-icon.png': 500,
};

/** Strings que indicam renderização de objetos não serializados */
const STRINGIFIED = ['[object Object]', '[object Module]', '[object Promise]'];

async function exists(path) {
  try {
    await stat(path);
    return true;
  } catch {
    return false;
  }
}

async function findOutputDir() {
  for (const candidate of ['dist/client', 'dist', 'build', 'out']) {
    const path = join(ROOT, candidate);
    if (await exists(join(path, 'index.html'))) return path;
  }
  return null;
}

async function walk(directory, match) {
  const found = [];
  try {
    const entries = await readdir(directory, { withFileTypes: true });
    for (const entry of entries) {
      const path = join(directory, entry.name);
      if (entry.isDirectory()) {
        found.push(...(await walk(path, match)));
      } else if (match(entry.name)) {
        found.push(path);
      }
    }
  } catch (err) {
    // Retorna encontrados até agora se houver erro de permissão
  }
  return found;
}

async function run() {
  const failures = [];
  const note = (msg) => console.log(`  ${msg}`);

  console.log('--- IES Core: Executando verify-build ---');
  const out = await findOutputDir();
  if (!out) {
    console.error('verify-build ERRO: Nenhum diretório de saída encontrado contendo index.html (verificado dist/client, dist, build, out).');
    process.exit(1);
  }
  note(`Diretório de compilação localizado: ${out.replace(ROOT, '')}`);

  // 1. Verificação de Páginas HTML
  const pages = await walk(out, (name) => name.endsWith('.html'));
  if (pages.length === 0) {
    failures.push('Nenhuma página HTML foi gerada no diretório de saída.');
  }

  const stringified = [];
  for (const page of pages) {
    const html = await readFile(page, 'utf8');
    if (STRINGIFIED.some((s) => html.includes(s))) {
      stringified.push(page);
    }
  }

  if (stringified.length > 0) {
    failures.push(
      `${stringified.length} de ${pages.length} páginas contêm objetos não serializados (ex.: "[object Object]").\n` +
      stringified.slice(0, 5).map((p) => `      ${p.replace(out, '')}`).join('\n')
    );
  } else {
    note(`Páginas HTML verificadas: ${pages.length}, nenhuma renderização corrompida.`);
  }

  // 2. Verificação de Integridade de Assets Binários Essenciais (se existirem)
  for (const [name, minBytes] of Object.entries(REQUIRED_ASSETS)) {
    const assetPath = join(out, name);
    if (await exists(assetPath)) {
      const { size } = await stat(assetPath);
      if (size < minBytes) {
        failures.push(`Asset ${name} possui apenas ${size} bytes (mínimo esperado: ${minBytes} bytes).`);
      }
    }
  }

  // Verificação de Magic Bytes para favicon PNG (se existir)
  const pngPath = join(out, 'favicon-32x32.png');
  if (await exists(pngPath)) {
    const pngBuffer = await readFile(pngPath).catch(() => null);
    if (pngBuffer && !(pngBuffer[0] === 0x89 && pngBuffer[1] === 0x50 && pngBuffer[2] === 0x4e && pngBuffer[3] === 0x47)) {
      failures.push('favicon-32x32.png não possui a assinatura de magic bytes de um arquivo PNG válido.');
    }
  }

  // Conclusão
  if (failures.length > 0) {
    console.error('\nverify-build FALHOU:');
    for (const f of failures) console.error(`  [X] ${f}`);
    process.exit(1);
  }

  console.log('verify-build SUCESSO: Saída de build íntegra e aprovada pelo Portão 1.\n');
}

run().catch((err) => {
  console.error('Erro na execução do verify-build:', err);
  process.exit(1);
});
