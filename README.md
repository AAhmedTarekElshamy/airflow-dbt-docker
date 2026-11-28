# Airflow 3.4 + dbt-snowflake (Docker)

Airflow شغال في Docker، ومعاه dbt-snowflake معزول في venv داخل الـ image، بيشغّل مشروع dbt على Snowflake.

مشروع dbt نفسه في repo منفصل: `finance-dbt-airflow`.

## المكونات
- `Dockerfile`: image مبني على `apache/airflow:3.4.0` ومعاه dbt-core و dbt-snowflake.
- `docker-compose.yaml`: تشغيل Airflow (Postgres, Redis, Scheduler, API server, Worker...).
- `dags/finance_dbt_pipeline.py`: DAG بيشغّل `dbt run` ثم `dbt test`.
- `.env.example`: أسماء المتغيرات المطلوبة (بدون قيم حساسة).

## التشغيل

1. انسخ `.env.example` لـ `.env` وعدّل القيم:
   ```bash
   cp .env.example .env
   ```
   - `FERNET_KEY`: ولّده بالأمر ده:
     ```bash
     python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
     ```
   - `DBT_PROJECT_DIR_HOST`: مسار مشروع dbt على جهازك.
   - `DBT_PROFILES_DIR_HOST`: مسار فولدر `profiles.yml` (فيه بيانات Snowflake).

2. عدّل `profiles.yml` (خارج الـ repo) ببيانات Snowflake بتاعتك. الباسورد يفضل فيه، ومتتشاركش.

3. شغّل:
   ```bash
   docker compose build
   docker compose up -d
   ```

4. افتح `http://localhost:8081` وسجّل بـ `airflow` / `airflow`، وفعّل DAG `finance_dbt_pipeline` واضغط **Trigger**.

## ملاحظات
- الـ `--no-partial-parse` في الـ DAG بيحل مشكلة الـ cache لما dbt يتشغّل من Windows وWSL مع بعض.
- ده إعداد تعليمي للبيئة المحلية، مش للـ production.
