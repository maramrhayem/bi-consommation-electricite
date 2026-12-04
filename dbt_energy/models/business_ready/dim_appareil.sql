select
    dense_rank() over (order by appliance_type) as appareil_id,
    appliance_type                              as type_appareil
from (select distinct appliance_type from {{ ref('stg_energy') }})