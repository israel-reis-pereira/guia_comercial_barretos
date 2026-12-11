"""
Filtra empresas ativas de Barretos-SP (código de município 6209) a partir dos
arquivos brutos dos Dados Abertos do CNPJ (ESTABELE + EMPRECSV) em streaming,
sem carregar os arquivos de GB na memória RAM.

Saída gerada: `dados_das_empresas/barretos_empresas_ativas.csv` (UTF-8).
"""

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ARQ_ESTABELE = (
    BASE_DIR
    / "dados_das_empresas"
    / "dados_abertos"
    / "Estabelecimentos0"
    / "K3241.K03200Y0.D61010.ESTABELE"
)
ARQ_EMPRECSV = (
    BASE_DIR
    / "dados_das_empresas"
    / "dados_abertos"
    / "Empresas0"
    / "K3241.K03200Y0.D61010.EMPRECSV"
)
SAIDA_CSV = BASE_DIR / "dados_das_empresas" / "barretos_empresas_ativas.csv"

COD_MUN = "6209"  # Barretos (SP)
SIT_ATIVA = "02"  # 02 = Ativa

# Índices oficiais conforme dados_das_empresas/dados_abertos/cnpj-metadados.md
COL_BASICO = 0
COL_ORDEM = 1
COL_DV = 2
COL_MATRIZ_FILIAL = 3
COL_FANTASIA = 4
COL_SITUACAO = 5
COL_CNAE_PRINCIPAL = 11
COL_TIPO_LOG = 13
COL_LOGRADOURO = 14
COL_NUMERO = 15
COL_COMPLEMENTO = 16
COL_BAIRRO = 17
COL_CEP = 18
COL_UF = 19
COL_MUN = 20
COL_DDD1 = 21
COL_TEL1 = 22


def formatar_cnpj(basico: str, ordem: str, dv: str) -> str:
    """Formata os 14 dígitos do CNPJ."""
    raw = f"{basico.zfill(8)}{ordem.zfill(4)}{dv.zfill(2)}"
    return f"{raw[:2]}.{raw[2:5]}.{raw[5:8]}/{raw[8:12]}-{raw[12:14]}"


def montar_endereco(row: list[str]) -> str:
    """Concatena tipo, logradouro, número e complemento de forma limpa."""
    tipo = row[COL_TIPO_LOG].strip()
    log = row[COL_LOGRADOURO].strip()
    num = row[COL_NUMERO].strip()
    comp = row[COL_COMPLEMENTO].strip()
    base = " ".join(p for p in [tipo, log] if p)
    if num and num.upper() != "S/N":
        base = f"{base}, {num}" if base else num
    elif num:
        base = f"{base}, S/N" if base else "S/N"
    if comp:
        base = f"{base} - {comp}"
    return base


def main() -> None:
    if not ARQ_ESTABELE.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {ARQ_ESTABELE}")
    if not ARQ_EMPRECSV.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {ARQ_EMPRECSV}")

    ativos: list[dict[str, str]] = []
    cnpjs_alvo: set[str] = set()

    # 1. Varredura em streaming dos estabelecimentos ativos em Barretos-SP
    with ARQ_ESTABELE.open(
        mode="r", encoding="latin1", newline="", buffering=1024 * 1024
    ) as f:
        reader = csv.reader(f, delimiter=";", quotechar='"')
        for row in reader:
            if len(row) <= COL_TEL1:
                continue
            if row[COL_MUN].strip() != COD_MUN:
                continue
            if row[COL_SITUACAO].strip() != SIT_ATIVA:
                continue

            basico = row[COL_BASICO].strip()
            ddd = row[COL_DDD1].strip()
            tel = row[COL_TEL1].strip()
            telefone = f"({ddd}) {tel}" if ddd and tel else tel

            ativos.append(
                {
                    "cnpj_basico": basico,
                    "cnpj": formatar_cnpj(basico, row[COL_ORDEM].strip(), row[COL_DV].strip()),
                    "matriz_filial": "Matriz" if row[COL_MATRIZ_FILIAL].strip() == "1" else "Filial",
                    "nome_fantasia": row[COL_FANTASIA].strip(),
                    "cnae_principal": row[COL_CNAE_PRINCIPAL].strip(),
                    "endereco": montar_endereco(row),
                    "bairro": row[COL_BAIRRO].strip(),
                    "cep": row[COL_CEP].strip(),
                    "uf": row[COL_UF].strip(),
                    "telefone": telefone,
                }
            )
            cnpjs_alvo.add(basico)

    # 2. Cruzamento com EMPRECSV apenas para os cnpj_basico encontrados
    empresas: dict[str, tuple[str, str]] = {}
    if cnpjs_alvo:
        faltantes = len(cnpjs_alvo)
        with ARQ_EMPRECSV.open(
            mode="r", encoding="latin1", newline="", buffering=1024 * 1024
        ) as f:
            reader = csv.reader(f, delimiter=";", quotechar='"')
            for row in reader:
                if not row:
                    continue
                basico = row[0].strip()
                if basico in cnpjs_alvo and basico not in empresas:
                    razao = row[1].strip() if len(row) > 1 else ""
                    porte = row[5].strip() if len(row) > 5 else ""
                    empresas[basico] = (razao, porte)
                    if len(empresas) == faltantes:
                        break

    # 3. Exportação em UTF-8 com BOM para abertura direta no Excel/planilhas
    SAIDA_CSV.parent.mkdir(parents=True, exist_ok=True)
    colunas = [
        "cnpj",
        "matriz_filial",
        "razao_social",
        "nome_fantasia",
        "cnae_principal",
        "porte",
        "endereco",
        "bairro",
        "cep",
        "uf",
        "telefone",
    ]
    with SAIDA_CSV.open(mode="w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=colunas, delimiter=";")
        writer.writeheader()
        for item in ativos:
            razao, porte = empresas.get(item["cnpj_basico"], ("", ""))
            writer.writerow(
                {
                    "cnpj": item["cnpj"],
                    "matriz_filial": item["matriz_filial"],
                    "razao_social": razao,
                    "nome_fantasia": item["nome_fantasia"],
                    "cnae_principal": item["cnae_principal"],
                    "porte": porte,
                    "endereco": item["endereco"],
                    "bairro": item["bairro"],
                    "cep": item["cep"],
                    "uf": item["uf"],
                    "telefone": item["telefone"],
                }
            )

    print(f"Concluído: {len(ativos)} estabelecimentos ativos de Barretos exportados para {SAIDA_CSV}")


if __name__ == "__main__":
    main()
