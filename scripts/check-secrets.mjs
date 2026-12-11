/**
 * check-secrets.mjs — IES Core Secret Scanner
 * 
 * Inspeciona arquivos modificados recentemente ou arquivos do projeto
 * à procura de segredos expostos acidentalmente (chaves de API, senhas, etc.).
 */
import { readdir, readFile, stat } from 'node:fs/promises';
import { join } from 'node:path';

const ROOT = process.cwd();

const SECRET_PATTERNS = [
  { name: 'Chave OpenAI', regex: /sk-[a-zA-Z0-9]{32,}/ },
  { name: 'Chave AWS Access Key', regex: /AKIA[0-9A-Z]{16}/ },
  { name: 'Chave Privada RSA/SSH', regex: /-----BEGIN (RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----/ },
  { name: 'Token GitHub', regex: /gh[pousr]_[A-Za-z0-9_]{36,}/ },
  { name: 'String de Conexão com Senha', regex: /(mongodb|postgres|mysql):\/\/[^:]+:[^@]+@/ },
  { name: 'Chave Secreta Genérica', regex: /(api_key|api_secret|auth_token)\s*[:=]\s*['"][a-zA-Z0-9_\-]{20,}['"]/i }
];

const IGNORED_PATHS = [
  'node_modules',
  '.git',
  '.env',
  '.env.local',
  'dist',
  'build'
];

async function scanFile(filePath) {
  try {
    const content = await readFile(filePath, 'utf8');
    const hits = [];
    for (const pat of SECRET_PATTERNS) {
      if (pat.regex.test(content)) {
        hits.push(pat.name);
      }
    }
    return hits;
  } catch {
    return [];
  }
}

async function walk(dir) {
  const files = [];
  try {
    const entries = await readdir(dir, { withFileTypes: true });
    for (const entry of entries) {
      if (IGNORED_PATHS.includes(entry.name)) continue;
      const full = join(dir, entry.name);
      if (entry.isDirectory()) {
        files.push(...(await walk(full)));
      } else if (entry.name.endsWith('.md') || entry.name.endsWith('.json') || entry.name.endsWith('.ts') || entry.name.endsWith('.js') || entry.name.endsWith('.astro')) {
        files.push(full);
      }
    }
  } catch {}
  return files;
}

async function main() {
  const files = await walk(ROOT);
  let leaks = 0;

  for (const file of files) {
    const hits = await scanFile(file);
    if (hits.length > 0) {
      console.error(`ALERTA DE SEGURANÇA: Possível segredo encontrado em ${file.replace(ROOT, '')}: ${hits.join(', ')}`);
      leaks++;
    }
  }

  if (leaks > 0) {
    console.error(`\nVarredura interrompida: ${leaks} arquivo(s) com suspeita de credenciais expostas.`);
    process.exit(1);
  }
  // Se limpo, sai normalmente sem ruído
}

main();
