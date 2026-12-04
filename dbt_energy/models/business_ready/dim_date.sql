select
    usage_date                        as date_id,
    year(usage_date)                  as annee,
    month(usage_date)                 as mois,
    monthname(usage_date)             as nom_mois,
    dayofweekiso(usage_date)          as jour_semaine,
    dayname(usage_date)               as nom_jour,
    any_value(season)                 as saison
from {{ ref('stg_energy') }}
group by usage_date