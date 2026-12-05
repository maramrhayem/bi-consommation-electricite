# Analyse de la consommation d'électricité

![CI/CD dbt](https://github.com/maramrhayem/bi-consommation-electricite/actions/workflows/dbt.yml/badge.svg)

Projet BI – ISG Bizerte · **Maram Rhayem** et **Zaineb Znaidi**

Analyse de 100 000 mesures de consommation électrique (dataset Kaggle *Smart Home Energy Consumption*) selon la température, la saison et le type d'appareil.

## Architecture

```
PostgreSQL → Debezium/Kafka → MinIO → Snowflake → dbt → Power BI
```

| Couche Snowflake | Contenu |
|---|---|
| RAW | Données brutes |
| CLEANED | Données nettoyées (dbt) |
| BUSINESS_READY | Schéma en étoile : `fait_consommation`, `dim_date`, `dim_appareil`, `dim_foyer` |

## Contenu du dépôt

- `docker-compose.yml`, `connectors/`, `loader/` : ingestion PostgreSQL → Kafka → MinIO → Snowflake (Zaineb)
- `dbt_energy/` : modèles et tests dbt (Maram)
- `sql/` : scripts Snowflake
- `powerbi/` : tableau de bord
- `.github/` : CI/CD GitHub Actions

## CI/CD (GitHub Actions)

- À chaque Pull Request : dbt construit et teste les modèles dans un schéma de test (`DBT_CI`).
- À chaque merge dans `main` : dbt met à jour les tables utilisées par Power BI (`DBT_MRHAYEM`).
- Les identifiants Snowflake sont stockés dans les Secrets GitHub.

## Résultat principal

La consommation moyenne reste stable (environ 1,5 kWh), quelles que soient la température et la saison.
