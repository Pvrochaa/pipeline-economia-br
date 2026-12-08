# Pipeline de Dados Econômicos do Brasil

Pipeline de engenharia de dados que coleta indicadores econômicos (Selic, IPCA, dólar)
de APIs públicas, organiza em um banco analítico e disponibiliza para análise.

> Projeto em construção, feito como estudo e portfólio.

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
- [ ] Fase 5: Automação e testes
- [ ] Fase 6: Dashboard e documentação

## Estrutura
```
src/        código do pipeline
data/raw/   dados brutos baixados das APIs
docs/       diagramas e documentação
```
