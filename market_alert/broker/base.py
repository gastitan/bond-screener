from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol, Iterable


@dataclass
class BondQuote:
    isin: str
    bid: float
    ask: float
    timestamp: datetime


class BrokerAdapter(Protocol):
    """
    Abstract broker interface.

    Concrete implementations adapt different broker APIs to this protocol.
    """

    name: str

    def fetch_corporate_bond_quotes(self) -> Iterable[BondQuote]:
        """Return latest quotes for relevant corporate bonds."""
        ...

