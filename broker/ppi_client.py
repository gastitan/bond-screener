"""
PPI broker client implementation.

Wraps the PPI Python SDK behind the BrokerClient interface for Bond Radar.
"""

from __future__ import annotations

import logging
from datetime import datetime

from ppi_client.models.estimate_bonds import EstimateBonds
from ppi_client.ppi import PPI

from config.settings import settings
from broker.broker_interface import BrokerClient
from models.market_types import BondMetrics, OrderBook

logger = logging.getLogger(__name__)

_PRIMARY_INSTRUMENT_TYPE = "ON"
_FALLBACK_INSTRUMENT_TYPE = "BONOS"
_SETTLEMENT = "A-24HS"

# Fallback order for get_book: instrument priority ON then BONOS, settlement priority A-24HS then INMEDIATA.
_GET_BOOK_INSTRUMENTS = ("ON", "BONOS")
_GET_BOOK_SETTLEMENTS = ("A-24HS", "INMEDIATA")


class PPIBrokerClient(BrokerClient):
    """Broker client implementation using the PPI API."""

    def __init__(
        self,
        api_key: str | None = None,
        api_secret: str | None = None,
        sandbox: bool | None = None,
    ) -> None:
        self._api_key = api_key if api_key is not None else settings.PPI_API_KEY
        self._api_secret = api_secret if api_secret is not None else settings.PPI_API_SECRET
        self._ppi = PPI(sandbox=sandbox if sandbox is not None else settings.PPI_SANDBOX)
        self._logged_in = False

    def login(self) -> None:
        """Authenticate with PPI using API key and secret."""
        #logger.info("PPI sandbox mode: %s", self._ppi.sandbox)
        self._ppi.account.login_api(self._api_key, self._api_secret)
        self._logged_in = True
        logger.info("PPI login successful")

    def get_price(self, ticker: str) -> float | None:
        """Return the current market price for the ticker, or None if unavailable."""
        for instrument_type, label in [
            (_PRIMARY_INSTRUMENT_TYPE, "ON"),
            (_FALLBACK_INSTRUMENT_TYPE, "BONOS"),
        ]:
            try:
                logger.debug(
                    "Fetching price for %s (instrument=%s settlement=%s)",
                    ticker,
                    instrument_type,
                    _SETTLEMENT,
                )
                data = self._ppi.marketdata.current(ticker, instrument_type, _SETTLEMENT)
                price_value = data.get("price")
                if price_value is None:
                    logger.warning("Missing price in %s response for %s", label, ticker)
                    continue
                price = float(price_value)
                logger.debug("get_price %s -> %s", ticker, price)
                return price
            except Exception as e:
                message = str(e)
                if "Instrument not found" in message:
                    logger.debug("Instrument not found for ticker %s", ticker)
                    return None
                logger.warning("Failed to fetch market data for %s: %s", ticker, message)
        return None

    def get_book(self, ticker: str) -> OrderBook | None:
        """Return first level of the order book: bid, ask, bid_size, ask_size.

        Tries (ON, A-24HS), (ON, INMEDIATA), (BONOS, A-24HS), (BONOS, INMEDIATA) until one succeeds.
        Returns None if all combinations fail (e.g. wrong instrument type or settlement).
        """
        logger.debug("Fetching order book for %s", ticker)
        combinations = [
            (inst, sett)
            for inst in _GET_BOOK_INSTRUMENTS
            for sett in _GET_BOOK_SETTLEMENTS
        ]
        for idx, (instrument, settlement) in enumerate(combinations):
            if idx > 0:
                logger.debug(
                    "Retrying %s with instrument=%s settlement=%s",
                    ticker,
                    instrument,
                    settlement,
                )
            try:
                data = self._ppi.marketdata.book(ticker, instrument, settlement)
            except Exception as e:
                message = str(e)
                if "Instrument not found" in message:
                    logger.debug("Instrument not found for ticker %s", ticker)
                    return None
                logger.warning("Failed to fetch market data for %s: %s", ticker, message)
                return None
            if data.get("error") == "Internal Error":
                continue
            bids = data.get("bids") or []
            offers = data.get("offers") or []
            if not bids and not offers:
                continue
            bid = float(bids[0]["price"]) if bids else 0.0
            bid_size = float(bids[0]["quantity"]) if bids else 0.0
            ask = float(offers[0]["price"]) if offers else 0.0
            ask_size = float(offers[0]["quantity"]) if offers else 0.0
            order_book = OrderBook(
                bid=bid,
                ask=ask,
                bid_size=bid_size,
                ask_size=ask_size,
            )
            logger.debug("get_book %s -> bid=%s ask=%s", ticker, bid, ask)
            return order_book
        logger.warning(
            "get_book %s: all instrument/settlement combinations failed",
            ticker,
        )
        return None

    def estimate_bond(self, ticker: str, price: float) -> BondMetrics | None:
        """Return simplified bond metrics: tir, parity, duration, technical_value, or None if unavailable."""
        try:
            request = EstimateBonds(
                ticker=ticker,
                date=datetime.today().date(),
                quantityType="PAPELES",
                quantity=1,
                price=price,
            )
            response = self._ppi.marketdata.estimate_bonds(request)
        except Exception as e:
            message = str(e)
            if "Instrument not found" in message:
                logger.debug("Instrument not found for ticker %s", ticker)
                return None
            logger.warning(
                "estimate_bond failed for %s at price=%s: %s",
                ticker,
                price,
                message,
            )
            return None

        if not response or not isinstance(response, dict):
            logger.debug("estimate_bond %s returned invalid response: %s", ticker, response)
            return None

        logger.debug("Estimate raw response for %s: %s", ticker, response)
        item = response
        metrics = BondMetrics(
            tir=float(item.get("tir") or 0),
            parity=float(item.get("parity") or 0) * 100,
            duration=float(item.get("md") or 0),
            technical_value=float(item.get("technicalValue") or 0),
        )
        logger.debug(
            "estimate_bond %s @ %s -> tir=%s parity=%s",
            ticker,
            price,
            metrics.tir,
            metrics.parity,
        )
        return metrics
