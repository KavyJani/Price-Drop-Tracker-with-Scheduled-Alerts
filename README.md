# Price-Drop-Tracker-with-Scheduled-Alerts
A resilient Python price-drop tracker that monitors permitted public product pages on a schedule, logs price history in SQLite, handles HTTP 429 rate limits, retries, and broken HTML gracefully, and sends Telegram alerts when a price hits your target. Tested with pytest.
