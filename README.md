# Price-Drop-Tracker-with-Scheduled-Alerts

A resilient Python price monitor that checks permitted public product pages on a schedule, logs historical prices in **SQLite**, handles rate limits and broken HTML gracefully, and fires **Telegram alerts** when a price hits your target.

## Features
- **Scheduled Monitoring:** Runs checks automatically at a configurable interval (or once via `--once`).
- **Price History Database:** Stores timestamped checks in SQLite so you avoid duplicate spam alerts.
- **Fault-Tolerant Scraping:** Implements HTTP `429` rate-limit backoff, retries on network timeouts, and safe handling for missing/changed CSS selectors.
- **Telegram Alerts:** Sends instant notifications with the current price, target price, and product link (falls back to console logging if no token is set).
- **Tested with Pytest:** Includes unit tests for price parsing, SQLite history, and mocked HTML responses.

## Quickstart

### 1. Clone and install
```bash
git clone [https://github.com/](https://github.com/)<your-username>/price-drop-tracker.git
cd price-drop-tracker
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
