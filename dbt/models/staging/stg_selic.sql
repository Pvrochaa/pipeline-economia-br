-- Selic diária: renomeia colunas para nomes claros.
select
    data as data_ref,
    valor as selic_aa
from {{ source('raw', 'selic') }}
