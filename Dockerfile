FROM apache/airflow:3.4.0

# dbt في virtualenv منفصل عشان ما يتعارضش مع dependencies بتاعة Airflow
RUN python -m venv /opt/airflow/dbt_venv \
 && /opt/airflow/dbt_venv/bin/pip install --no-cache-dir --upgrade pip \
 && /opt/airflow/dbt_venv/bin/pip install --no-cache-dir \
      dbt-core==1.13.0b1 dbt-snowflake==1.12.5