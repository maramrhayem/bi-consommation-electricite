"""Charge les fichiers JSON Debezium du bucket MinIO dans ENERGY_DB.RAW.ENERGY_CONSUMPTION."""
import os
import tempfile

import boto3
import snowflake.connector

BUCKET = os.environ.get("MINIO_BUCKET", "energy-raw")
PREFIX = os.environ.get("MINIO_PREFIX", "topics/energy.public.energy_readings/")
FILE_FORMAT = "ENERGY_DB.RAW.FF_JSON"
STAGE = "ENERGY_DB.RAW.STG_MINIO"

COPY_SQL = f"""
COPY INTO ENERGY_DB.RAW.ENERGY_CONSUMPTION
    (HOME_ID, APPLIANCE_TYPE, ENERGY_KWH, USAGE_DATE, USAGE_TIME,
     OUTDOOR_TEMP_C, SEASON, HOUSEHOLD_SIZE)
FROM (
    SELECT
        $1:after:home_id::INT,
        $1:after:appliance_type::STRING,
        $1:after:energy_kwh::FLOAT,
        TRY_TO_DATE($1:after:reading_date::STRING),
        TRY_TO_TIME($1:after:reading_time::STRING),
        $1:after:outdoor_temp_c::FLOAT,
        $1:after:season::STRING,
        $1:after:household_size::INT
    FROM @{STAGE}
)
FILE_FORMAT = (FORMAT_NAME = '{FILE_FORMAT}')
ON_ERROR = 'CONTINUE'
"""


def main():
    s3 = boto3.client(
        "s3",
        endpoint_url=os.environ["MINIO_ENDPOINT"],
        aws_access_key_id=os.environ["MINIO_ACCESS_KEY"],
        aws_secret_access_key=os.environ["MINIO_SECRET_KEY"],
        region_name="us-east-1",
    )

    with tempfile.TemporaryDirectory() as tmp:
        count = 0
        paginator = s3.get_paginator("list_objects_v2")
        for page in paginator.paginate(Bucket=BUCKET, Prefix=PREFIX):
            for obj in page.get("Contents", []):
                key = obj["Key"]
                if not key.endswith(".json"):
                    continue
                local_name = os.path.basename(key).replace("+", "_")
                s3.download_file(BUCKET, key, os.path.join(tmp, local_name))
                count += 1

        print(f"{count} fichier(s) telecharge(s) depuis MinIO")
        if count == 0:
            return

        conn = snowflake.connector.connect(
            account=os.environ["SNOWFLAKE_ACCOUNT"],
            user=os.environ["SNOWFLAKE_USER"],
            password=os.environ["SNOWFLAKE_PASSWORD"],
            role=os.environ.get("SNOWFLAKE_ROLE"),
            warehouse=os.environ["SNOWFLAKE_WAREHOUSE"],
            database="ENERGY_DB",
            schema="RAW",
        )
        try:
            cur = conn.cursor()
            cur.execute(f"CREATE FILE FORMAT IF NOT EXISTS {FILE_FORMAT} TYPE = JSON")
            cur.execute(f"CREATE STAGE IF NOT EXISTS {STAGE} FILE_FORMAT = {FILE_FORMAT}")
            print(f"Format {FILE_FORMAT} et stage {STAGE} prets")
            cur.execute(
                f"PUT 'file://{tmp}/*.json' @{STAGE} AUTO_COMPRESS=TRUE OVERWRITE=FALSE"
            )
            print(f"Fichiers envoyes dans le stage {STAGE}")
            cur.execute(COPY_SQL)
            for row in cur.fetchall():
                print(row)
        finally:
            conn.close()


if __name__ == "__main__":
    main()
