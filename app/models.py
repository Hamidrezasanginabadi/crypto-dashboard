
from pydantic import BaseModel
from typing import List


class Price(BaseModel):
    symbol: str
    price: float
    ts: int


class PriceList(BaseModel):
    items: List[Price]
