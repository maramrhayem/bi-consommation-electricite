with source as (
    select * from {{ source('raw', 'energy_consumption') }}
)

select distinct
    home_id,
    trim(appliance_type)          as appliance_type,
    energy_kwh,
    usage_date,
    usage_time,
    hour(usage_time)              as usage_hour,
    month(usage_date)             as usage_month,
    year(usage_date)              as usage_year,
    outdoor_temp_c,
    trim(season)                  as season,
    household_size
from source
where home_id is not null
  and usage_date is not null
  and energy_kwh is not null
  and energy_kwh >= 0