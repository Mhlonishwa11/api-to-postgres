from extract import fetch_rates
from load import load_rates


def main() -> None:
    rows = fetch_rates()
    count = load_rates(rows)
    print(f"Upserted {count} FX rate records into PostgreSQL.")


if __name__ == "__main__":
    main()