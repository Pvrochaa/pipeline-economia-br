"""Testes da extração. Não acessam a internet: a API é simulada."""

from datetime import date
from unittest.mock import Mock, patch

import pandas as pd
import pytest
import requests

import extrair


def _resposta_falsa(json_data, erro=None):
    resposta = Mock()
    resposta.json.return_value = json_data
    resposta.raise_for_status.side_effect = erro
    return resposta


def test_extrair_serie_converte_tipos():
    dados = [
        {"data": "01/01/2024", "valor": "11.75"},
        {"data": "02/01/2024", "valor": "11.75"},
    ]
    with patch("extrair.requests.get", return_value=_resposta_falsa(dados)):
        tabela = extrair.extrair_serie(432, "01/01/2024", "02/01/2024")

    assert list(tabela.columns) == ["data", "valor"]
    assert pd.api.types.is_datetime64_any_dtype(tabela["data"])
    assert pd.api.types.is_float_dtype(tabela["valor"])
    assert tabela["data"].iloc[0] == pd.Timestamp(2024, 1, 1)  # dd/mm/aaaa lido certo
    assert tabela["valor"].iloc[0] == 11.75


def test_extrair_serie_usa_o_codigo_na_url():
    dados = [{"data": "01/01/2024", "valor": "1"}]
    with patch("extrair.requests.get", return_value=_resposta_falsa(dados)) as get:
        extrair.extrair_serie(433, "01/01/2024", "31/01/2024")

    url = get.call_args.args[0]
    assert "sgs.433" in url


def test_extrair_serie_propaga_erro_da_api():
    erro = requests.HTTPError("500")
    with patch("extrair.requests.get", return_value=_resposta_falsa([], erro)):
        with pytest.raises(requests.HTTPError):
            extrair.extrair_serie(432, "01/01/2024", "31/12/2025")


def test_todos_os_indicadores_tem_codigo_numerico():
    assert set(extrair.INDICADORES) == {"selic", "ipca", "dolar"}
    assert all(isinstance(c, int) for c in extrair.INDICADORES.values())


def test_periodo_termina_na_data_de_hoje():
    inicial, final = extrair.periodo(date(2026, 12, 8))
    assert inicial == "01/01/2020"
    assert final == "08/12/2026"
