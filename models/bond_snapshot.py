from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class BondSnapshot:
    """Aggregated market data for a single bond at a point in time."""

    ticker: str
    price: float
    bid: Optional[float]
    ask: Optional[float]
    bid_size: Optional[float]
    ask_size: Optional[float]
    tir: float
    parity: float
    duration: float
    technical_value: float
    timestamp: datetime

    def spread(self) -> float:
        """Return relative spread of the order book.

        Preferred calculation:
            (ask - bid) / bid

        Fallback when bid is missing:
            (ask - price) / price
        """
        bid = self.bid or 0
        ask = self.ask or 0
        if bid > 0:
            return (ask - bid) / bid

        if self.price > 0 and ask > 0:
            return (ask - self.price) / self.price

        return 0.0

