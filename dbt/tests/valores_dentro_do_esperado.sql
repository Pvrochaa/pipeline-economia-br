-- Teste de sanidade: devolve as linhas com valores absurdos.
-- Se vier qualquer linha, o teste FALHA (o dbt espera zero linhas).
select *
from {{ ref('indicadores_mensais') }}
where selic_fim_mes not between 0 and 50      -- % a.a.
   or ipca_mensal not between -3 and 10       -- % ao mês
   or dolar_medio not between 1 and 20        -- R$
