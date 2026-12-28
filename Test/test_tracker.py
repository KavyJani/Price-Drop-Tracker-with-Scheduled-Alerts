from pathlib import Path
from unittest.mock import MagicMock, patch
from tracker.database import get_last_price, init_db, record_price
from tracker.scraper import fetch_price, parse_price


def test_parse_price_formats():
    assert parse_price("£51.77") == 51.77
    assert parse_price("$1,299.50") == 1299.50
    assert parse_price("₹2,499") == 2499.0
    assert parse_price("Out of stock") is None


def test_database_history(tmp_path: Path):
    db = str(tmp_path / "test.db")
    init_db(db)
    assert get_last_price("https://example.com/item", db) is None

    record_price("Demo Item", "https://example.com/item", 99.0, 80.0, db)
    record_price("Demo Item", "https://example.com/item", 75.0, 80.0, db)
    assert get_last_price("https://example.com/item", db) == 75.0


@patch("tracker.scraper.requests.get")
def test_fetch_price_success(mock_get):
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.text = "<html><body><p class='price_color'>£42.50</p></body></html>"
    mock_get.return_value = mock_resp

    price = fetch_price("https://example.com/book", "p.price_color")
    assert price == 42.50


@patch("tracker.scraper.requests.get")
def test_fetch_price_missing_selector(mock_get):
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.text = "<html><body><p>No price here</p></body></html>"
    mock_get.return_value = mock_resp

    assert fetch_price("https://example.com/broken", "p.price_color") is None
