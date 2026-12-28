from datetime import datetime, timezone
import httpx

URL = "https://open.er-api.com/v6/latest/USD"
TARGET_CURRENCIES = ["ZAR", "EUR", "GBP", "JPY"]


def fetch_rates() -> list[dict]:
    with httpx.Client(timeout=10.0) as client:
        response = client.get(URL)
        response.raise_for_status()
        data = response.json()

    if data.get("result") != "success":
        raise ValueError(f"API returned unexpected result: {data}")

    updated_at = datetime.fromtimestamp(
        data["time_last_update_unix"], tz=timezone.utc
    )

    records = []
    for code in TARGET_CURRENCIES:
        rate = data["rates"].get(code)
        if rate is not None:
            records.append({
                "base_currency": "USD",
                "target_currency": code,
                "exchange_rate": float(rate),
                "as_of_utc": updated_at.isoformat(),
            })
    return records