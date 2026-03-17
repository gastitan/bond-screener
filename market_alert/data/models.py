from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass
class BondSnapshot:
    isin: str
    bid: float
    ask: float
    mid: float
    timestamp: datetime

