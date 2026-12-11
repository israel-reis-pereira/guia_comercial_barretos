import { z } from 'zod';

/**
 * Schema oficial de um estabelecimento comercial do Guia de Barretos.
 * Espelha exatamente as colunas de `public/modelo-negocios.csv` e garante
 * validação estrita em tempo de compilação (build-time) e nos testes.
 */
export const FaixaPrecoSchema = z.enum(['$', '$$', '$$$', '$$$$']);

export const StatusVerificacaoSchema = z.enum([
  'verified',
  'unverified',
  'needs_review',
  'inactive',
]);

const optionalUrl = z.string().url().nullable().optional().or(z.literal(''));

export const BusinessSchema = z.object({
  id: z.string().min(1, 'id obrigatório'),
  nome: z.string().min(2, 'nome obrigatório'),
  legalName: z.string().nullable().optional(),
  cnpj: z.string().nullable().optional(),
  categoriaPrincipal: z.string().min(1, 'categoriaPrincipal obrigatória'),
  subcategoria: z.string().nullable().optional(),
  descricao: z.string().nullable().optional(),
  bairro: z.string().min(1, 'bairro obrigatório'),
  endereco: z.string().nullable().optional(),
  cep: z.string().nullable().optional(),
  telefone: z.string().nullable().optional(),
  whatsapp: z.string().nullable().optional(),
  websiteUrl: optionalUrl,
  instagramUrl: optionalUrl,
  faixaPreco: FaixaPrecoSchema.nullable().optional(),
  horarioFuncionamento: z.string().nullable().optional(),
  imageUrl: z.string().nullable().optional(),
  fonteDaInformacao: z.string().min(1).default('Curadoria Própria'),
  statusVerificacao: StatusVerificacaoSchema.default('unverified'),
  dataVerificacao: z.string().min(1, 'dataVerificacao obrigatória'),
  createdAt: z.string().min(1, 'createdAt obrigatório'),
  updatedAt: z.string().min(1, 'updatedAt obrigatório'),
});

export const BusinessListSchema = z.array(BusinessSchema);

export type Business = z.infer<typeof BusinessSchema>;

/**
 * Registros fictícios usados apenas quando o visitante ativa o modo demonstração.
 */
export const DEMO_BUSINESSES: Business[] = [
  {
    id: 'demo-cafe-do-centro',
    nome: 'Café do Centro (DEMO)',
    categoriaPrincipal: 'Alimentação',
    subcategoria: 'Cafeteria',
    descricao: 'Registro fictício para demonstrar a apresentação de um estabelecimento.',
    bairro: 'Centro',
    endereco: 'Endereço fictício — não utilizar',
    telefone: null,
    whatsapp: null,
    websiteUrl: null,
    instagramUrl: null,
    faixaPreco: '$$',
    horarioFuncionamento: 'Horário ilustrativo',
    fonteDaInformacao: 'Dados fictícios de demonstração',
    statusVerificacao: 'unverified',
    dataVerificacao: '2026-01-01',
    createdAt: '2026-01-01',
    updatedAt: '2026-01-01',
  },
  {
    id: 'demo-oficina-exemplo',
    nome: 'Oficina Exemplo (DEMO)',
    categoriaPrincipal: 'Automotivo',
    subcategoria: 'Mecânica',
    descricao: 'Empresa inteiramente inventada, usada apenas para visualizar os cards.',
    bairro: 'Jardim América',
    endereco: null,
    telefone: null,
    whatsapp: null,
    websiteUrl: null,
    instagramUrl: null,
    faixaPreco: '$$$',
    horarioFuncionamento: null,
    fonteDaInformacao: 'Dados fictícios de demonstração',
    statusVerificacao: 'needs_review',
    dataVerificacao: '2026-01-01',
    createdAt: '2026-01-01',
    updatedAt: '2026-01-01',
  },
  {
    id: 'demo-clinica-modelo',
    nome: 'Clínica Modelo (DEMO)',
    categoriaPrincipal: 'Saúde',
    subcategoria: 'Clínica',
    descricao: 'Exemplo visual sem vínculo com qualquer clínica real.',
    bairro: 'Baroni',
    endereco: null,
    telefone: null,
    whatsapp: null,
    websiteUrl: null,
    instagramUrl: null,
    faixaPreco: null,
    horarioFuncionamento: null,
    fonteDaInformacao: 'Dados fictícios de demonstração',
    statusVerificacao: 'unverified',
    dataVerificacao: '2026-01-01',
    createdAt: '2026-01-01',
    updatedAt: '2026-01-01',
  },
];
