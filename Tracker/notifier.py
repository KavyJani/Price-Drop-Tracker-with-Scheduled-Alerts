import requests
from .config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID


def send_alert(product_name: str, price: float, target_price: float, url: str) -> bool:
    """Send a Telegram alert if configured; otherwise log to console."""
    message = (
        f"🚨 Price Drop Alert!\n"
        f"Product: {product_name}\n"
        f"Current Price: {price:.2f}\n"
        f"Target Price: {target_price:.2f}\n"
        f"Link: {url}"
    )

    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print(f"[LOCAL ALERT - Telegram not configured]\n{message}\n")
        return False

    endpoint = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    try:
        res = requests.post(
            endpoint,
            json={"chat_id": TELEGRAM_CHAT_ID, "text": message},
            timeout=10,
        )
        res.raise_for_status()
        print(f"[ALERT SENT] Telegram notification sent for {product_name}")
        return True
    except requests.RequestException as exc:
        print(f"[ALERT ERROR] Failed to send Telegram message: {exc}")
        return False 
