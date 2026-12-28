import argparse
import json
import time
from pathlib import Path
import schedule

from .config import CHECK_INTERVAL_MINUTES
from .database import get_last_price, init_db, record_price
from .notifier import send_alert
from .scraper import fetch_price


def check_products(config_path: str = "products.json") -> None:
    path = Path(config_path)
    if not path.exists():
        print(f"[ERROR] Watchlist file '{config_path}' not found.")
        return

    products = json.loads(path.read_text(encoding="utf-8"))
    for item in products:
        name = item["name"]
        url = item["url"]
        selector = item["css_selector"]
        target = float(item["target_price"])

        print(f"Checking: {name} ...")
        price = fetch_price(url, selector)
        if price is None:
            continue

        last_price = get_last_price(url)
        record_price(name, url, price, target)
        print(f"  → Current: {price:.2f} | Target: {target:.2f} | Previous: {last_price}")

        # Trigger alert when at/below target and either first check or newly dropped
        if price <= target and (last_price is None or last_price > target or price < last_price):
            send_alert(name, price, target, url)


def main():
    parser = argparse.ArgumentParser(description="Price-Drop Tracker with Scheduled Alerts")
    parser.add_argument("--once", action="store_true", help="Run a single check and exit")
    parser.add_argument("--config", default="products.json", help="Path to watchlist JSON")
    args = parser.parse_args()

    init_db()

    if args.once:
        check_products(args.config)
        return

    print(f"Starting scheduler: checking every {CHECK_INTERVAL_MINUTES} minutes. Press Ctrl+C to stop.")
    check_products(args.config)
    schedule.every(CHECK_INTERVAL_MINUTES).minutes.do(check_products, args.config)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()
