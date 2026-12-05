# Analyse de la consommation d'électricité

![CI/CD dbt](https://github.com/maramrhayem/bi-consommation-electricite/actions/workflows/dbt.yml/badge.svg)

Projet BI – ISG Bizerte · **Maram Rhayem** et **Zaineb Znaidi**

Analyse de 100 000 mesures de consommation électrique (dataset Kaggle *Smart Home Energy Consumption*) selon la température, la saison et le type d'appareil.

## Architecture

```
PostgreSQL → Debezium/Kafka → MinIO → Snowflake → dbt → Power BI
                 orchestré par Airflow · testé par GitHub Actions
```

| Couche Snowflake | Contenu |
|---|---|
| RAW | Données brutes |
| CLEANED | Données nettoyées (dbt) |
| BUSINESS_READY | Schéma en étoile : `fait_consommation`, `dim_date`, `dim_appareil`, `dim_foyer` |

## Contenu du dépôt

- `ingestion/` : PostgreSQL, Kafka, Debezium, MinIO, loader Snowflake et Airflow (Zaineb)
- `dbt_energy/` : modèles et tests dbt (Maram)
- `sql/` : scripts Snowflake
- `powerbi/` : tableau de bord
- `.github/` : CI/CD GitHub Actions
- `docs/` : captures d'écran

## Orchestration (Airflow)

Le DAG `energy_pipeline` enchaîne automatiquement : chargement MinIO → Snowflake, puis `dbt run` et `dbt test`.

## CI/CD (GitHub Actions)

- À chaque Pull Request : dbt construit et teste les modèles dans un schéma de test (`DBT_CI`).
- À chaque merge dans `main` : dbt met à jour les tables utilisées par Power BI (`DBT_MRHAYEM`).
- Les identifiants sont stockés dans les Secrets GitHub et dans un fichier `.env` non versionné.

## Résultat principal

La consommation moyenne reste stable (environ 1,5 kWh), quelles que soient la température et la saison.

## Captures

**Tableau de bord**

![Dashboard](docs/dashboard.png)

**Schéma en étoile**

![Schéma en étoile](docs/schema_etoile.png)

**Couches Snowflake**

![Snowflake](docs/snowflake_couches.png)

**Tests dbt**

![Tests dbt](docs/dbt_test.png)

**CI GitHub Actions**

![CI](docs/ci_github.png)
