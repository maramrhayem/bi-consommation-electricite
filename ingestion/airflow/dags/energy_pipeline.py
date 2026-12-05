"""DAG du pipeline energie : MinIO (S3) -> Snowflake RAW -> dbt (cleaned, business_ready)."""
from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

DBT_VENV = "/home/airflow/dbt_venv"
DBT_PROJECT = "/opt/airflow/dbt_energy"
DBT_PROFILES = "/tmp/dbt_profiles"

DBT_BUILD_CMD = f"""
set -e

# 1. Installer dbt dans un environnement separe (une seule fois)
if [ ! -x {DBT_VENV}/bin/dbt ]; then
  python -m venv {DBT_VENV}
  {DBT_VENV}/bin/pip install --quiet --default-timeout=120 --retries 10 dbt-snowflake "dbt-core<1.13"
fi

# 2. Generer profiles.yml a partir des variables d'environnement (.env)
mkdir -p {DBT_PROFILES}
cat > {DBT_PROFILES}/profiles.yml <<EOF
default:
  target: airflow
  outputs:
    airflow:
      type: snowflake
      account: $SNOWFLAKE_ACCOUNT
      user: $SNOWFLAKE_USER
      password: "$SNOWFLAKE_PASSWORD"
      role: $SNOWFLAKE_ROLE
      warehouse: $SNOWFLAKE_WAREHOUSE
      database: ENERGY_DB
      schema: ${{DBT_SCHEMA:-DBT_MRHAYEM}}
      threads: 4
EOF

# 3. Construire et tester les modeles
cd {DBT_PROJECT}
{DBT_VENV}/bin/dbt deps --profiles-dir {DBT_PROFILES}
{DBT_VENV}/bin/dbt build --profiles-dir {DBT_PROFILES}
"""

with DAG(
    dag_id="energy_pipeline",
    description="MinIO (S3) -> Snowflake RAW -> dbt",
    start_date=datetime(2026, 12, 1),
    schedule="@daily",
    catchup=False,
    tags=["energie"],
) as dag:

    minio_to_snowflake_raw = BashOperator(
        task_id="minio_to_snowflake_raw",
        bash_command="python /opt/airflow/loader/load_to_snowflake.py",
    )

    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=DBT_BUILD_CMD,
    )

    minio_to_snowflake_raw >> dbt_build
