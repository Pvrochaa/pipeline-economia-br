-- Dólar diário (só dias úteis), cotação de venda em reais.
select
    data as data_ref,
    valor as dolar_venda
from {{ source('raw', 'dolar') }}
