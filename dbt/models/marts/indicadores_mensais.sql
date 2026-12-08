-- Junta os três indicadores em uma linha por mês.
-- Selic e dólar são diários, então resumimos cada um no mês;
-- o IPCA já é mensal.
with selic as (
    select
        date_trunc('month', data_ref) as mes_ref,
        arg_max(selic_aa, data_ref) as selic_fim_mes
    from {{ ref('stg_selic') }}
    group by 1
),

dolar as (
    select
        date_trunc('month', data_ref) as mes_ref,
        round(avg(dolar_venda), 4) as dolar_medio
    from {{ ref('stg_dolar') }}
    group by 1
)

select
    ipca.mes_ref,
    selic.selic_fim_mes,
    ipca.ipca_mensal,
    dolar.dolar_medio
from {{ ref('stg_ipca') }} as ipca
left join selic using (mes_ref)
left join dolar using (mes_ref)
order by ipca.mes_ref
