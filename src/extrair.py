"""Extrai indicadores econômicos da API do Banco Central (SGS) e salva em CSV.

Fonte: https://api.bcb.gov.br (Sistema Gerenciador de Séries Temporais).
Cada indicador é uma "série" com um código numérico.
"""

from pathlib import Path

import pandas as pd
import requests

# nome do arquivo -> código da série no Banco Central
INDICADORES = {
    "selic": 432,  # meta da taxa Selic (% a.a.)
    "ipca": 433,  # IPCA, variação mensal (%)
    "dolar": 1,  # dólar americano, cotação de venda (R$)
}

PASTA_RAW = Path(__file__).resolve().parent.parent / "data" / "raw"


def extrair_serie(codigo: int, data_inicial: str, data_final: str) -> pd.DataFrame:
    """Baixa uma série do Banco Central entre duas datas (dd/mm/aaaa)."""
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
    parametros = {
        "formato": "json",
        "dataInicial": data_inicial,
        "dataFinal": data_final,
    }
    resposta = requests.get(url, params=parametros, timeout=30)
    resposta.raise_for_status()  # se a API der erro, o script para aqui

    tabela = pd.DataFrame(resposta.json())  # lista de dicionários -> tabela
    tabela["data"] = pd.to_datetime(tabela["data"], format="%d/%m/%Y")
    tabela["valor"] = pd.to_numeric(tabela["valor"])
    return tabela


def main() -> None:
    PASTA_RAW.mkdir(parents=True, exist_ok=True)
    for nome, codigo in INDICADORES.items():
        tabela = extrair_serie(codigo, "01/01/2024", "31/12/2025")
        destino = PASTA_RAW / f"{nome}.csv"
        tabela.to_csv(destino, index=False)
        print(f"{nome}: {len(tabela)} linhas -> {destino.name}")


if __name__ == "__main__":
    main()
