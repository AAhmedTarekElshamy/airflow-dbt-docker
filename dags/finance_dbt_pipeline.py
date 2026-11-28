from datetime import datetime

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

DBT = "/opt/airflow/dbt_venv/bin/dbt"
PROJECT = "/opt/airflow/finance_project"

with DAG(
    dag_id="finance_dbt_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["dbt", "snowflake"],
) as dag:

    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command=f"cd {PROJECT} && {DBT} run --target dev",
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command=f"cd {PROJECT} && {DBT} test --target dev",
    )

    dbt_run >> dbt_test
