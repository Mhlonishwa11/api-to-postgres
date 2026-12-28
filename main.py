import logging
from pathlib import Path


from extract import fetch_rates
from load import load_rates

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/pipeline.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger("Rand_Watch")

def main() -> None:
    try:
        rows = fetch_rates()
        count = load_rates(rows)
        logger.info("Upserted %s FX rate records into PostgreSQL.", count)
    except Exception:
        logger.exception("Rand_Watch pipeline run failed.")    
        raise


if __name__ == "__main__":
    main()


