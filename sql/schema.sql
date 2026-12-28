CREATE TABLE IF NOT EXISTS public.fx_rates (
    base_currency   TEXT NOT NULL,
    target_currency TEXT NOT NULL,
    exchange_rate   DOUBLE PRECISION NOT NULL,
    as_of_utc       TIMESTAMPTZ NOT NULL,
    ingested_at     TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fx_rates_pkey PRIMARY KEY (base_currency, target_currency, as_of_utc)
);	