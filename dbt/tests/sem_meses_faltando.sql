-- Teste de completude: devolve os "buracos" na sequência de meses.
-- Se algum mês sumir entre o primeiro e o último, o teste FALHA.
with esperado as (
    select unnest(generate_series(
        (select min(mes_ref) from {{ ref('indicadores_mensais') }}),
        (select max(mes_ref) from {{ ref('indicadores_mensais') }}),
        interval 1 month
    ))::date as mes_ref
)

select esperado.mes_ref
from esperado
left join {{ ref('indicadores_mensais') }} as real using (mes_ref)
where real.mes_ref is null
