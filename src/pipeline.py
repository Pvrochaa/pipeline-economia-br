"""Roda o pipeline completo, na ordem: extrair -> carregar -> transformar (dbt).

Uso:  python src/pipeline.py
"""

import subprocess
import sys
from pathlib import Path

import carregar
import extrair

PASTA_DBT = Path(__file__).resolve().parent.parent / "dbt"

# roda o dbt "build" (cria os modelos e executa os testes) dentro da pasta dbt/
COMANDO_DBT = (
    "import sys; from dbt.cli.main import dbtRunner; "
    "sys.exit(0 if dbtRunner().invoke(sys.argv[1:]).success else 1)"
)


def transformar() -> None:
    subprocess.run(
        [sys.executable, "-c", COMANDO_DBT, "build", "--profiles-dir", "."],
        cwd=PASTA_DBT,
        check=True,  # se o dbt falhar (inclusive teste), o pipeline para com erro
    )


def main() -> None:
    print("1/3 Extraindo dados do Banco Central...")
    extrair.main()
    print("\n2/3 Carregando no DuckDB...")
    carregar.main()
    print("\n3/3 Transformando com dbt (modelos + testes)...")
    transformar()
    print("\nPipeline concluído com sucesso.")


if __name__ == "__main__":
    main()
