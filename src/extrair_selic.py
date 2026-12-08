"""Extrai a meta da taxa Selic da API do Banco Central (SGS) e salva em CSV.

Fonte: https://api.bcb.gov.br (Sistema Gerenciador de Séries Temporais).
Série 432 = meta da taxa Selic definida pelo Copom.
"""

from pathlib import Path

import pandas as pd
import requests

CODIGO_SERIE = 432  # cada indicador no Banco Central tem um número
URL = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{CODIGO_SERIE}/dados"

PASTA_RAW = Path(__file__).resolve().parent.parent / "data" / "raw"


def extrair_selic(data_inicial: str, data_final: str) -> pd.DataFrame:
    """Baixa a Selic entre duas datas (formato dd/mm/aaaa) e devolve uma tabela."""
    parametros = {
        "formato": "json",
        "dataInicial": data_inicial,
        "dataFinal": data_final,
    }
    resposta = requests.get(URL, params=parametros, timeout=30)
    resposta.raise_for_status()  # se a API der erro, o script para aqui

    tabela = pd.DataFrame(resposta.json())  # lista de dicionários -> tabela
    tabela["data"] = pd.to_datetime(tabela["data"], format="%d/%m/%Y")
    tabela["valor"] = pd.to_numeric(tabela["valor"])
    return tabela


if __name__ == "__main__":
    selic = extrair_selic("01/01/2024", "31/12/2025")
    PASTA_RAW.mkdir(parents=True, exist_ok=True)
    destino = PASTA_RAW / "selic.csv"
    selic.to_csv(destino, index=False)
    print(f"{len(selic)} linhas salvas em {destino}")
    print(selic.head())
    print(selic.tail())
