-- IPCA mensal: a data vem como o 1º dia do mês.
select
    data as mes_ref,
    valor as ipca_mensal
from {{ source('raw', 'ipca') }}
