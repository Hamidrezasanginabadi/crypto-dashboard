
from fastapi import APIRouter, HTTPException
from typing import List

from .db import get_latest_prices, get_prices_for_symbol
from .models import Price, PriceList

router = APIRouter(prefix="/api", tags=["prices"])


@router.get("/latest", response_model=PriceList)
def latest(limit: int = 50):
    rows = get_latest_prices(limit=limit)
    items: List[Price] = [
        Price(symbol=row["symbol"], price=row["price"], ts=row["ts"]) for row in rows
    ]
    return PriceList(items=items)


@router.get("/symbol/{symbol}", response_model=PriceList)
def by_symbol(symbol: str, limit: int = 200):
    rows = get_prices_for_symbol(symbol, limit=limit)
    if not rows:
        raise HTTPException(status_code=404, detail="No data for symbol")
    items: List[Price] = [
        Price(symbol=row["symbol"], price=row["price"], ts=row["ts"]) for row in rows
    ]
    return PriceList(items=items)
