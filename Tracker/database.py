import sqlite3
from datetime import datetime, timezone
from typing import Optional
from .config import DB_PATH


def get_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str = DB_PATH) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS price_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                url TEXT NOT NULL,
                price REAL NOT NULL,
                target_price REAL NOT NULL,
                checked_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def record_price(
    product_name: str,
    url: str,
    price: float,
    target_price: float,
    db_path: str = DB_PATH,
) -> None:
    now = datetime.now(timezone.utc).isoformat()
    with get_connection(db_path) as conn:
        conn.execute(
            """
            INSERT INTO price_history (product_name, url, price, target_price, checked_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (product_name, url, price, target_price, now),
        )
        conn.commit()


def get_last_price(url: str, db_path: str = DB_PATH) -> Optional[float]:
    with get_connection(db_path) as conn:
        row = conn.execute(
            """
            SELECT price FROM price_history
            WHERE url = ?
            ORDER BY id DESC
            LIMIT 1
            """,
            (url,),
        ).fetchone()
        return float(row["price"]) if row else None
