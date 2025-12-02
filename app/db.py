
import sqlite3
from pathlib import Path
from typing import List

DB_PATH = Path(__file__).resolve().parent.parent / "crypto.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT NOT NULL,
            price REAL NOT NULL,
            ts INTEGER NOT NULL
        )
        '''
    )
    conn.commit()
    conn.close()


def insert_price(symbol: str, price: float, ts: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO prices (symbol, price, ts) VALUES (?, ?, ?)",
        (symbol, price, ts),
    )
    conn.commit()
    conn.close()


def get_latest_prices(limit: int = 50):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT symbol, price, ts FROM prices ORDER BY ts DESC LIMIT ?",
        (limit,),
    )
    rows = cur.fetchall()
    conn.close()
    return rows


def get_prices_for_symbol(symbol: str, limit: int = 200):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT symbol, price, ts FROM prices WHERE symbol = ? ORDER BY ts DESC LIMIT ?",
        (symbol, limit),
    )
    rows = cur.fetchall()
    conn.close()
    return rows
