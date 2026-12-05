FROM python:3.11-slim
RUN pip install --no-cache-dir boto3 snowflake-connector-python
WORKDIR /app
COPY load_to_snowflake.py .
CMD ["python", "load_to_snowflake.py"]
