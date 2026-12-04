select
    home_id                      as foyer_id,
    max(household_size)          as taille_foyer
from {{ ref('stg_energy') }}
group by home_id