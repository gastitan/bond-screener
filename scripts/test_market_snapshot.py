#!/usr/bin/env python3
"""
Test script to validate the market snapshot and collector pipeline.

Usage (from project root):
    PYTHONPATH=. python scripts/test_market_snapshot.py

Requires config from .env.{dev|test|prod} (see .env.example).
"""

import logging
import sys
from pathlib import Path

from config.settings import settings

# Ensure project root is on path when running script directly
_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

from broker.ppi_client import PPIBrokerClient  # noqa: E402
from data.market_collector import MarketCollector  # noqa: E402


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def main() -> None:
    client = PPIBrokerClient()
    client.login()

    collector = MarketCollector(client)

    print("ticker\tprice\tbid\task\ttir\tparity\tspread")
    for ticker in settings.TICKERS_TO_MONITOR:
        try:
            snapshot = collector.collect_snapshot(ticker)
            if snapshot is None:
                logger.warning("No snapshot available for %s", ticker)
                print(f"{ticker}\tMISSING_DATA")
                continue

            print(
                f"{snapshot.ticker}\t"
                f"{snapshot.price}\t"
                f"{snapshot.bid}\t"
                f"{snapshot.ask}\t"
                f"{snapshot.tir}\t"
                f"{snapshot.parity}\t"
                f"{snapshot.spread()}"
            )
        except Exception as exc:  # noqa: BLE001
            logger.exception("Error collecting snapshot for %s: %s", ticker, exc)
            print(f"{ticker}\tERROR\t{exc}")

    logger.info("Market snapshot test run completed")


if __name__ == "__main__":
    main()

