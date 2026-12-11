import { describe, expect, it } from 'vitest';
import rawEmpresas from '../data/empresas.json';
import { BusinessListSchema, DEMO_BUSINESSES } from '../schemas/business';

describe('Schema de empresas do Guia Comercial de Barretos', () => {
  it('valida todos os registros reais em src/data/empresas.json', () => {
    const parsed = BusinessListSchema.safeParse(rawEmpresas);
    expect(parsed.success).toBe(true);
  });

  it('valida os registros fictícios do modo demonstração', () => {
    const parsed = BusinessListSchema.safeParse(DEMO_BUSINESSES);
    expect(parsed.success).toBe(true);
    expect(DEMO_BUSINESSES.length).toBeGreaterThanOrEqual(3);
  });
});
