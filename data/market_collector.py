from __future__ import annotations

import logging
from datetime import datetime
from typing import Optional

from broker.broker_interface import BrokerClient
from models.bond_snapshot import BondSnapshot
from utils.price import normalize_bond_price

logger = logging.getLogger(__name__)


class MarketCollector:
    """Collects and aggregates market data for a single bond."""

    def __init__(self, broker: BrokerClient) -> None:
        self._broker = broker

    def collect_snapshot(self, ticker: str) -> Optional[BondSnapshot]:
        """Collect a single market snapshot for the given ticker.

        Returns None if the underlying data cannot be obtained.
        """
        raw_price = self._broker.get_price(ticker)
        normalized_price = normalize_bond_price(raw_price)
        if normalized_price is None:
            logger.info("Skipping %s due to missing price", ticker)
            return None

        if normalized_price <= 0:
            logger.warning("Invalid price for %s: %s", ticker, normalized_price)
            return None

        book = self._broker.get_book(ticker)
        if book is None:
            logger.debug("Order book for %s unavailable; continuing without book", ticker)
        elif book.bid == 0.0 and book.ask == 0.0:
            logger.warning("Order book for %s has zero bid and ask; continuing without book", ticker)
            book = None

        metrics = self._broker.estimate_bond(ticker, normalized_price)
        if metrics is None:
            logger.info(
                "Skipping %s due to incomplete market data (price=%s book=%s metrics=%s)",
                ticker,
                normalized_price,
                book is not None,
                metrics is not None,
            )
            return None

        if metrics.parity > 200 or metrics.parity < 20:
            logger.warning(
                "Suspicious parity for %s: %s (price=%s)",
                ticker,
                metrics.parity,
                normalized_price,
            )
        if metrics.tir < -20 or metrics.tir > 100:
            logger.warning(
                "Suspicious TIR for %s: %s (price=%s)",
                ticker,
                metrics.tir,
                normalized_price,
            )

        logger.debug(
            "Snapshot for %s: raw_price=%s normalized_price=%s",
            ticker,
            raw_price,
            normalized_price,
        )
        snapshot = BondSnapshot(
            ticker=ticker,
            price=normalized_price,
            bid=book.bid if book else None,
            ask=book.ask if book else None,
            bid_size=book.bid_size if book else None,
            ask_size=book.ask_size if book else None,
            tir=metrics.tir,
            parity=metrics.parity,
            duration=metrics.duration,
            technical_value=metrics.technical_value,
            timestamp=datetime.utcnow(),
        )

        logger.debug(
            "Collected snapshot for %s: price=%s bid=%s ask=%s tir=%s parity=%s",
            ticker,
            snapshot.price,
            snapshot.bid,
            snapshot.ask,
            snapshot.tir,
            snapshot.parity,
        )
        return snapshot

