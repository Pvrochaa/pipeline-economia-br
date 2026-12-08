"""Exemplos de consultas SQL sobre o banco DuckDB."""

from pathlib import Path

import duckdb

BANCO = Path(__file__).resolve().parent.parent / "data" / "economia.duckdb"

CONSULTAS = {
    "Selic no último dia de cada ano": """
        SELECT year(data) AS ano, arg_max(valor, data) AS selic_final
        FROM raw.selic
        GROUP BY ano
        ORDER BY ano
    """,
    "IPCA acumulado por ano (%)": """
        SELECT year(data) AS ano,
               round((exp(sum(ln(1 + valor / 100))) - 1) * 100, 2) AS ipca_acumulado
        FROM raw.ipca
        GROUP BY ano
        ORDER BY ano
    """,
    "Dólar: média, mínima e máxima por ano": """
        SELECT year(data) AS ano,
               round(avg(valor), 4) AS media,
               min(valor) AS minimo,
               max(valor) AS maximo
        FROM raw.dolar
        GROUP BY ano
        ORDER BY ano
    """,
}

if __name__ == "__main__":
    con = duckdb.connect(str(BANCO), read_only=True)
    for titulo, sql in CONSULTAS.items():
        print(f"\n== {titulo}")
        print(con.execute(sql).df().to_string(index=False))
    con.close()
