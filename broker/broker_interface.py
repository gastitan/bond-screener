"""
Abstract broker client interface for the Bond Radar project.

Isolates broker-specific APIs behind a clean interface so the rest of the system
does not depend directly on the broker implementation.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from models.market_types import BondMetrics, OrderBook


class BrokerClient(ABC):
    """Abstract interface for broker API access."""

    @abstractmethod
    def login(self) -> None:
        """Authenticate with the broker. Must be called before other operations."""
        ...

    @abstractmethod
    def get_price(self, ticker: str) -> Optional[float]:
        """Return the current market price for the given ticker, or None if unavailable."""
        ...

    @abstractmethod
    def get_book(self, ticker: str) -> Optional[OrderBook]:
        """Return the order book (bid/ask and sizes) for the given ticker, or None if unavailable."""
        ...

    @abstractmethod
    def estimate_bond(self, ticker: str, price: float) -> Optional[BondMetrics]:
        """Return bond metrics (TIR, parity, duration, etc.) for the given ticker and price, or None if unavailable."""
        ...
