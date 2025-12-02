
import asyncio
from typing import List

from .services import fetch_and_store
from .db import init_db


SYMBOLS: List[str] = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]


async def price_worker() -> None:
    init_db()
    while True:
        await fetch_and_store(SYMBOLS)
        await asyncio.sleep(60)
