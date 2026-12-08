"""Carrega os CSVs de data/raw em um banco DuckDB (data/economia.duckdb).

DuckDB é um banco de dados que vive em um único arquivo, sem servidor.
Aqui criamos uma tabela por indicador, no schema "raw" (dados brutos).
"""

from pathlib import Path

import duckdb

RAIZ = Path(__file__).resolve().parent.parent
PASTA_RAW = RAIZ / "data" / "raw"
BANCO = RAIZ / "data" / "economia.duckdb"

INDICADORES = ["selic", "ipca", "dolar"]


def main() -> None:
    con = duckdb.connect(str(BANCO))
    con.execute("CREATE SCHEMA IF NOT EXISTS raw")
    for nome in INDICADORES:
        csv = (PASTA_RAW / f"{nome}.csv").as_posix()
        # CREATE OR REPLACE: rodar de novo não duplica dados
        con.execute(
            f"CREATE OR REPLACE TABLE raw.{nome} AS "
            f"SELECT * FROM read_csv_auto('{csv}')"
        )
        linhas = con.execute(f"SELECT count(*) FROM raw.{nome}").fetchone()[0]
        print(f"raw.{nome}: {linhas} linhas")
    con.close()


if __name__ == "__main__":
    main()
