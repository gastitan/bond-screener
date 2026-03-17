from __future__ import annotations

from datetime import datetime, timezone
from typing import Iterable

from .base import BondQuote, BrokerAdapter


class DemoBrokerAdapter:
    """
    Simple in-memory broker adapter that returns hard-coded quotes.
    Useful for development, tests, and demos.
    """

    name = "demo"

    def fetch_corporate_bond_quotes(self) -> Iterable[BondQuote]:
        now = datetime.now(timezone.utc)
        return [
            BondQuote(isin="US0000000001", bid=99.2, ask=100.1, timestamp=now),
            BondQuote(isin="US0000000002", bid=101.5, ask=102.3, timestamp=now),
        ]

