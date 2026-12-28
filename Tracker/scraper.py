import re
import time
from typing import Optional
import requests
from bs4 import BeautifulSoup
from .config import MAX_RETRIES, REQUEST_TIMEOUT

HEADERS = {
    "User-Agent": "PriceDropTrackerBot/1.0 (+https://github.com/<your-username>/price-drop-tracker)",
    "Accept-Language": "en-US,en;q=0.9",
}


def parse_price(raw_text: str) -> Optional[float]:
    """Extract a numeric price from strings like '£51.77', '$1,299.00', or '₹2,499'."""
    cleaned = raw_text.replace(",", "").strip()
    match = re.search(r"\d+(?:\.\d{1,2})?", cleaned)
    return float(match.group(0)) if match else None


def fetch_price(url: str, css_selector: str, max_retries: int = MAX_RETRIES) -> Optional[float]:
    """Fetch a public page with retries and parse its price using css_selector."""
    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)

            # Respect rate limits
            if response.status_code == 429:
                wait_time = 2**attempt
                print(f"[RATE LIMIT] 429 on {url}. Waiting {wait_time}s (attempt {attempt}/{max_retries})")
                time.sleep(wait_time)
                continue

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            element = soup.select_one(css_selector)
            if not element:
                print(f"[PARSE ERROR] Selector '{css_selector}' not found on {url}")
                return None

            price = parse_price(element.get_text())
            if price is None:
                print(f"[PARSE ERROR] Could not parse price from '{element.get_text()}'")
                return None

            return price

        except requests.RequestException as exc:
            wait_time = 2**attempt
            print(f"[NETWORK ERROR] {exc} (attempt {attempt}/{max_retries}). Retrying in {wait_time}s...")
            if attempt < max_retries:
                time.sleep(wait_time)

    return None
