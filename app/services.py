
import time
from typing import List
import httpx

from .db import insert_price

BINANCE_URL = "https://api.binance.com/api/v3/ticker/price"


async def fetch_price(symbol: str) -> float:
    async with httpx.AsyncClient(timeout=5) as client:
        resp = await client.get(BINANCE_URL, params={"symbol": symbol})
        resp.raise_for_status()
        data = resp.json()
        return float(data["price"])


async def fetch_and_store(symbols: List[str]) -> None:
    ts = int(time.time())
    for sym in symbols:
        try:
            price = await fetch_price(sym)
            insert_price(sym, price, ts)
        except Exception:
            # In a production project you would log the error
            continue
