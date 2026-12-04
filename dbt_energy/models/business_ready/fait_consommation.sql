select
    row_number() over (order by s.usage_date, s.usage_time, s.home_id) as consommation_id,
    s.usage_date                 as date_id,
    a.appareil_id,
    s.home_id                    as foyer_id,
    s.usage_hour                 as heure,
    s.energy_kwh                 as consommation_kwh,
    s.outdoor_temp_c             as temperature_c,
    case
        when s.outdoor_temp_c < 10 then 'Froid'
        when s.outdoor_temp_c < 20 then 'Doux'
        else 'Chaud'
    end                          as tranche_temperature
from {{ ref('stg_energy') }} s
join {{ ref('dim_appareil') }} a
  on s.appliance_type = a.type_appareil