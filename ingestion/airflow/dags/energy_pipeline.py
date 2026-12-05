"""DAG du pipeline energie : charge les donnees de MinIO (S3) vers Snowflake RAW."""
from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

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
