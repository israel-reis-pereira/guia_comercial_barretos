
import fs from "node:fs";
import path from "node:path";

const arquivo = path.resolve("src/data/empresas.json");

const dados = JSON.parse(
  fs.readFileSync(arquivo, "utf-8")
);

if (!Array.isArray(dados)) {
  throw new Error("O arquivo JSON não contém um array.");
}

const problemas = [];

dados.forEach((empresa, indice) => {
  const nome = empresa?.nome;

  if (typeof nome !== "string" || nome.trim().length < 2) {
    problemas.push({
      indice,
      registro: indice + 1,
      nome: nome ?? "(ausente)",
      cnpj: empresa?.cnpj ?? "(não informado)",
      razao_social: empresa?.razao_social ?? "(não informada)",
    });
  }
});

console.log("\n=== AUDITORIA DO CAMPO NOME ===");
console.log(`Total de registros: ${dados.length}`);
console.log(`Registros com problemas: ${problemas.length}`);

if (problemas.length > 0) {
  console.table(problemas);
} else {
  console.log("Nenhum problema encontrado.");
}
