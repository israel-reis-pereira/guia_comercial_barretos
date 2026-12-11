"""
Converte dados curados de empresas (de CSV no formato `public/modelo-negocios.csv`
ou de blocos colados em `docs/anotacoes/modelo_de_como_copiei_dados_da_empresa.md`)
para `src/data/empresas.json`, preservando o schema oficial validado pelo Zod.

Uso:
  python scripts/importar_curadoria.py --csv caminho/para/curados.csv
  python scripts/importar_curadoria.py --md docs/anotacoes/modelo_de_como_copiei_dados_da_empresa.md
"""

import argparse
import csv
import json
import re
import unicodedata
from datetime import date
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SAIDA_JSON = BASE_DIR / "src" / "data" / "empresas.json"

CAMPOS_OPCIONAIS = [
    "legalName",
    "cnpj",
    "subcategoria",
    "descricao",
    "endereco",
    "cep",
    "telefone",
    "whatsapp",
    "websiteUrl",
    "instagramUrl",
    "faixaPreco",
    "horarioFuncionamento",
    "imageUrl",
]


def gerar_slug(texto: str) -> str:
    """Gera um slug kebab-case único a partir do nome da empresa."""
    norm = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", norm.lower()).strip("-")
    return slug or "empresa"


def normalizar_url(valor: str | None) -> str | None:
    if not valor:
        return None
    v = valor.strip()
    if not v:
        return None
    if not re.match(r"^https?://", v, re.IGNORECASE):
        v = f"https://{v}"
    return v


def importar_csv(caminho: Path) -> list[dict]:
    hoje = date.today().isoformat()
    registros: list[dict] = []
    with caminho.open("r", encoding="utf-8-sig", newline="") as f:
        amostra = f.read(2048)
        f.seek(0)
        delimitador = ";" if amostra.count(";") > amostra.count(",") else ","
        reader = csv.DictReader(f, delimiter=delimitador)
        for row in reader:
            limpo = {k.strip(): (v.strip() if isinstance(v, str) and v.strip() else None) for k, v in row.items() if k}
            nome = limpo.get("nome") or limpo.get("nome_fantasia") or limpo.get("razao_social")
            bairro = limpo.get("bairro")
            categoria = limpo.get("categoriaPrincipal") or "Comércio e Serviços"
            if not nome or not bairro:
                continue

            item: dict = {
                "id": limpo.get("id") or gerar_slug(nome),
                "nome": nome,
                "categoriaPrincipal": categoria,
                "bairro": bairro,
                "fonteDaInformacao": limpo.get("fonteDaInformacao") or "Curadoria Própria",
                "statusVerificacao": limpo.get("statusVerificacao") or "unverified",
                "dataVerificacao": limpo.get("dataVerificacao") or hoje,
                "createdAt": limpo.get("createdAt") or hoje,
                "updatedAt": limpo.get("updatedAt") or hoje,
            }
            for campo in CAMPOS_OPCIONAIS:
                item[campo] = limpo.get(campo)
            item["websiteUrl"] = normalizar_url(item.get("websiteUrl"))
            item["instagramUrl"] = normalizar_url(item.get("instagramUrl"))
            registros.append(item)
    return registros


def importar_blocos_md(caminho: Path) -> list[dict]:
    """Extrai blocos separados por `---` do arquivo de coleta do Google Maps."""
    conteudo = caminho.read_text(encoding="utf-8")
    blocos = [b.strip() for b in re.split(r"\n-{3,}\n", conteudo) if b.strip()]
    hoje = date.today().isoformat()
    registros: list[dict] = []
    ids_vistos: set[str] = set()

    padrao_end = re.compile(r"^(.+?)\s*-\s*([^,-]+),\s*Barretos\s*-\s*SP(?:,\s*(\d{5}-\d{3}))?", re.IGNORECASE)
    padrao_tel = re.compile(r"\(\d{2}\)\s*\d{4,5}-\d{4}")
    padrao_url = re.compile(r"^[a-z0-9.-]+\.[a-z]{2,}(?:/[^\s]*)?$", re.IGNORECASE)

    for bloco in blocos:
        linhas = [ln.strip() for ln in bloco.splitlines() if ln.strip()]
        if not linhas:
            continue
        nome = linhas[0]
        categoria = "Comércio e Serviços"
        for ln in linhas[1:6]:
            if not re.match(r"^[\d,(]+$", ln) and ln not in {"Visão geral", "Avaliações", "Sobre"}:
                categoria = ln.split("·")[0].strip()
                break

        endereco = None
        bairro = "Barretos"
        cep = None
        telefone = None
        website = None

        for ln in linhas:
            m_end = padrao_end.search(ln)
            if m_end and not endereco:
                endereco = m_end.group(1).strip()
                bairro = m_end.group(2).strip()
                cep = m_end.group(3)
            m_tel = padrao_tel.search(ln)
            if m_tel and not telefone:
                telefone = m_tel.group(0)
            if padrao_url.match(ln) and not website and "barretos" not in ln.lower():
                website = normalizar_url(ln)

        slug_base = gerar_slug(nome)
        slug = slug_base
        n = 2
        while slug in ids_vistos:
            slug = f"{slug_base}-{n}"
            n += 1
        ids_vistos.add(slug)

        registros.append(
            {
                "id": slug,
                "nome": nome,
                "legalName": None,
                "cnpj": None,
                "categoriaPrincipal": categoria,
                "subcategoria": None,
                "descricao": None,
                "bairro": bairro,
                "endereco": endereco,
                "cep": cep,
                "telefone": telefone,
                "whatsapp": None,
                "websiteUrl": website,
                "instagramUrl": None,
                "faixaPreco": None,
                "horarioFuncionamento": None,
                "imageUrl": None,
                "fonteDaInformacao": "Coleta local (revisão pendente)",
                "statusVerificacao": "needs_review",
                "dataVerificacao": hoje,
                "createdAt": hoje,
                "updatedAt": hoje,
            }
        )

    return registros


def main() -> None:
    parser = argparse.ArgumentParser(description="Importa curadoria para src/data/empresas.json")
    parser.add_argument("--csv", type=Path, help="Caminho para CSV no formato modelo-negocios.csv")
    parser.add_argument("--md", type=Path, help="Caminho para arquivo .md com blocos colados")
    args = parser.parse_args()

    if not args.csv and not args.md:
        parser.error("Informe --csv ou --md")

    novos: list[dict] = []
    if args.csv:
        novos.extend(importar_csv(args.csv))
    if args.md:
        novos.extend(importar_blocos_md(args.md))

    existentes: list[dict] = []
    if SAIDA_JSON.exists():
        existentes = json.loads(SAIDA_JSON.read_text(encoding="utf-8"))

    por_id = {item["id"]: item for item in existentes if "id" in item}
    for item in novos:
        por_id[item["id"]] = item

    SAIDA_JSON.write_text(
        json.dumps(list(por_id.values()), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Atualizado {SAIDA_JSON}: {len(por_id)} registro(s) no total ({len(novos)} processado(s)).")


if __name__ == "__main__":
    main()
