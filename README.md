# Pipeline de Dados Econômicos do Brasil

Pipeline de engenharia de dados que coleta indicadores econômicos (Selic, IPCA, dólar)
de APIs públicas, organiza em um banco analítico e disponibiliza para análise.

> Projeto em construção, feito como estudo e portfólio.

![Dashboard com Selic, IPCA e dólar](docs/dashboard.png)

## Objetivo
Praticar o ciclo completo de engenharia de dados: extração, armazenamento,
transformação, testes, automação e visualização.

## Stack (planejada)
- Python (requests, pandas)
- DuckDB
- dbt
- GitHub Actions
- Streamlit

## Roadmap
- [x] Fase 1: Fundação (repositório e ambiente)
- [x] Fase 2: Extração da API do Banco Central
- [x] Fase 3: Banco de dados e SQL
- [x] Fase 4: Transformação com dbt
- [ ] Fase 5: Automação e testes (feito: comando único e testes; falta: GitHub Actions)
- [ ] Fase 6: Dashboard e documentação (feito: dashboard e print no README)

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt

python src/pipeline.py          # extrai -> carrega no DuckDB -> transforma com dbt
python src/consultas.py         # exemplos de consultas SQL
streamlit run src/dashboard.py  # abre o dashboard no navegador
pytest                          # testes automatizados
```

## Como funciona
```
API do Banco Central (SGS)
        |  src/extrair.py
        v
data/raw/*.csv                  dados brutos
        |  src/carregar.py
        v
DuckDB: schema raw              tabelas brutas
        |  dbt (dbt/models)
        v
staging (views) -> marts        indicadores_mensais: Selic, IPCA e dólar por mês
        |  src/dashboard.py
        v
Dashboard Streamlit             cards, gráficos e filtro por ano
```

## Estrutura
```
src/        código do pipeline (extrair, carregar, pipeline, consultas, dashboard)
dbt/        modelos SQL e testes de qualidade de dados
tests/      testes automatizados em Python
data/raw/   dados brutos baixados das APIs
docs/       diagramas e documentação
```
