"""Dashboard Streamlit com os indicadores econômicos do Brasil.

Uso:  streamlit run src/dashboard.py
Lê a tabela final do dbt (main_marts.indicadores_mensais) no DuckDB.
"""

import time
from datetime import datetime
from pathlib import Path

import altair as alt
import duckdb
import pandas as pd
import streamlit as st

BANCO = Path(__file__).resolve().parent.parent / "data" / "economia.duckdb"

st.set_page_config(page_title="Economia BR", page_icon="📈", layout="wide")


UM_DIA = 24 * 60 * 60


@st.cache_resource(ttl=UM_DIA, show_spinner="Atualizando dados do Banco Central...")
def garantir_banco() -> None:
    """Monta o banco rodando o pipeline se ele não existir ou tiver mais de 1 dia.

    Em um servidor novo (como o Streamlit Cloud) o banco não existe, pois não
    vai para o GitHub; então o próprio dashboard o cria na primeira visita.
    """
    if BANCO.exists() and time.time() - BANCO.stat().st_mtime < UM_DIA:
        return
    try:
        import pipeline

        pipeline.main()
    except Exception as erro:  # sem internet, API fora do ar etc.
        if not BANCO.exists():
            raise
        st.warning(f"Não consegui atualizar os dados ({erro}). Mostrando os últimos disponíveis.")


@st.cache_data
def carregar_dados(versao_do_banco: float) -> pd.DataFrame:
    # versao_do_banco só serve para o cache renovar quando o arquivo muda
    con = duckdb.connect(str(BANCO), read_only=True)
    try:
        return con.execute(
            "select * from main_marts.indicadores_mensais order by mes_ref"
        ).df()
    finally:
        con.close()


def grafico_linha(df: pd.DataFrame, coluna: str, titulo: str, cor: str) -> alt.Chart:
    return (
        alt.Chart(df, title=titulo)
        .mark_line(color=cor, point=alt.OverlayMarkDef(size=14, color=cor))
        .encode(
            x=alt.X("mes_ref:T", title=None, axis=alt.Axis(format="%b/%y")),
            y=alt.Y(f"{coluna}:Q", title=None, scale=alt.Scale(zero=False)),
            tooltip=[
                alt.Tooltip("mes_ref:T", title="Mês", format="%m/%Y"),
                alt.Tooltip(f"{coluna}:Q", title=titulo, format=".2f"),
            ],
        )
        .properties(height=280)
    )


st.title("📈 Indicadores econômicos do Brasil")
st.caption("Fonte: Banco Central do Brasil (SGS) · pipeline com Python, DuckDB e dbt")

garantir_banco()

dados = carregar_dados(BANCO.stat().st_mtime)

# filtro de período
anos = sorted(dados["mes_ref"].dt.year.unique())
escolha = st.sidebar.multiselect("Anos", anos, default=anos)
df = dados[dados["mes_ref"].dt.year.isin(escolha)]
if df.empty:
    st.warning("Selecione ao menos um ano na barra lateral.")
    st.stop()

# números do último mês do período, comparados ao primeiro
ultimo, primeiro = df.iloc[-1], df.iloc[0]
col1, col2, col3 = st.columns(3)
col1.metric(
    "Selic (% a.a.)",
    f"{ultimo.selic_fim_mes:.2f}",
    f"{ultimo.selic_fim_mes - primeiro.selic_fim_mes:+.2f} p.p. no período",
    delta_color="off",  # juro maior não é nem bom nem ruim: cor neutra
)
col2.metric(
    "IPCA acumulado (%)",
    f"{((1 + df.ipca_mensal / 100).prod() - 1) * 100:.2f}",
    help="Inflação acumulada nos meses selecionados",
)
col3.metric(
    "Dólar médio (R$)",
    f"{ultimo.dolar_medio:.2f}",
    f"{(ultimo.dolar_medio / primeiro.dolar_medio - 1) * 100:+.1f}% no período",
    delta_color="off",
)
atualizado = datetime.fromtimestamp(BANCO.stat().st_mtime)
st.caption(
    f"Período: {df.mes_ref.min():%m/%Y} a {df.mes_ref.max():%m/%Y} · "
    f"dados atualizados em {atualizado:%d/%m/%Y %H:%M}"
)

g1, g2, g3 = st.columns(3)
g1.altair_chart(grafico_linha(df, "selic_fim_mes", "Selic (% a.a.)", "#1f77b4"), width="stretch")
g2.altair_chart(grafico_linha(df, "ipca_mensal", "IPCA mensal (%)", "#d62728"), width="stretch")
g3.altair_chart(grafico_linha(df, "dolar_medio", "Dólar médio (R$)", "#2ca02c"), width="stretch")

with st.expander("Ver tabela de dados"):
    tabela = df.assign(mes_ref=df["mes_ref"].dt.strftime("%m/%Y"))
    st.dataframe(
        tabela.rename(
            columns={
                "mes_ref": "Mês",
                "selic_fim_mes": "Selic (% a.a.)",
                "ipca_mensal": "IPCA (%)",
                "dolar_medio": "Dólar médio (R$)",
            }
        ),
        hide_index=True,
        width="stretch",
    )
