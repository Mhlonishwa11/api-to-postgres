# Rand_Watch

An automated Python-to-PostgreSQL ETL pipeline that extracts live USD exchange rates, validates records with Pydantic, and performs idempotent batch upserts into PostgreSQL.

## Architecture

1. **Extract (`extract.py`)** — Fetches live USD exchange rates from `open.er-api.com` (`GET /v6/latest/USD`) using `httpx` and checks the API response payload.
2. **Validate (`load.py`)** — Validates each record against the Pydantic `FxRateRecord` model before writing to the database.
3. **Load (`load.py`)** — Batch-upserts records into PostgreSQL (`Rand_Watch.public.fx_rates`) using `psycopg` with an `ON CONFLICT DO UPDATE` clause so repeated runs stay idempotent.
4. **Orchestrate & Log (`main.py`)** — Coordinates the pipeline run, writes `INFO` and exception logs to both the console and `logs/pipeline.log`, and raises cleanly on failure.

## Project Structure

```text
api-to-postgres/
├── main.py          # Pipeline entry point and logging configuration
├── extract.py       # API extraction and payload checks
├── load.py          # Pydantic validation and PostgreSQL upsert logic
├── .env.example     # Environment variable template (no real secrets)
├── requirements.txt # Python dependencies
├── .gitignore       # Excludes .env, .venv/, __pycache__/, and *.log
└── logs/            # Runtime log output (ignored by Git)