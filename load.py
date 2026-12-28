import os
from datetime import datetime
from typing import Iterable

import psycopg
from dotenv import load_dotenv
from pydantic import BaseModel, Field, PositiveFloat

load_dotenv()

class FxRateRecord(BaseModel):
    base_currency: str = Field(min_length=3, max_length=3)
    target_currency: str = Field(min_length=3, max_length=3)
    exchange_rate: PositiveFloat
    as_of_utc: datetime

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS fx_rates (
    base_currency text NOT NULL,
    target_currency text NOT NULL,
    exchange_rate DOUBLE PRECISION NOT NULL,
    as_of_utc TIMESTAMP WITH TIME ZONE NOT NULL,
    ingested_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    PRIMARY KEY (base_currency, target_currency, as_of_utc)
);
"""

UPSERT_SQL = """
INSERT INTO fx_rates (base_currency, target_currency, exchange_rate, as_of_utc)
VALUES (%(base_currency)s, %(target_currency)s, %(exchange_rate)s, %(as_of_utc)s)
ON CONFLICT (base_currency, target_currency, as_of_utc)
DO UPDATE SET
    exchange_rate = EXCLUDED.exchange_rate,
    ingested_at = now()
"""


def validate_records(raw_records: Iterable[dict]) -> list[FxRateRecord]:
    validated: list[FxRateRecord] = []
    for row in raw_records:
        validated.append(FxRateRecord.model_validate(row))
    return validated


def load_rates(raw_records: Iterable[dict]) -> int:
    database_url = os.environ.get("DATABASE_URL")
    if not database_url:
        raise RuntimeError("DATABASE_URL is missing from environment/.env")

    validated = validate_records(raw_records)
    payload = [record.model_dump() for record in validated]

    with psycopg.connect(database_url) as conn:
        with conn.cursor() as cur:
            cur.execute(CREATE_TABLE_SQL)
            cur.executemany(UPSERT_SQL, payload)
        conn.commit()

    return len(payload)

from extract import fetch_rates
from load import load_rates


def main() -> None:
    rows = fetch_rates()
    count = load_rates(rows)
    print(f"Upserted {count} FX rate records into PostgreSQL.")


if __name__ == "__main__":
    main()

