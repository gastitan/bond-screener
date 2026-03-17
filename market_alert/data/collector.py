from __future__ import annotations

from typing import Iterable

from market_alert.broker import BrokerAdapter
from .models import BondSnapshot


class MarketDataCollector:
    """
    Collects market data from a broker and transforms it into internal models.
    """

    def __init__(self, broker: BrokerAdapter) -> None:
        self._broker = broker

    def collect_bond_snapshots(self) -> Iterable[BondSnapshot]:
        snapshots: list[BondSnapshot] = []
        for quote in self._broker.fetch_corporate_bond_quotes():
            mid = (quote.bid + quote.ask) / 2.0
            snapshots.append(
                BondSnapshot(
                    isin=quote.isin,
                    bid=quote.bid,
                    ask=quote.ask,
                    mid=mid,
                    timestamp=quote.timestamp,
                )
            )
        return snapshots

