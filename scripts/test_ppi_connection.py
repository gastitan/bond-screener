#!/usr/bin/env python3
"""
Test script to validate the PPI broker integration.

Usage (from project root):
    PYTHONPATH=. python scripts/test_ppi_connection.py

Requires config from .env.{dev|test|prod} (see .env.example).
"""

import logging
import sys
from pathlib import Path

# Ensure project root is on path when running script directly
_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

from config.settings import settings
from broker.ppi_client import PPIBrokerClient

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def main() -> None:
    client = PPIBrokerClient()
    client.login()

    print("ticker\tprice\tbid\task\ttir\tparity")
    for ticker in settings.TICKERS_TO_MONITOR:
        price = client.get_price(ticker)
        if price is None:
            print(f"{ticker}\t-\t-\t-\t-\t-\tunable to collect market data")
            continue
        book = client.get_book(ticker)
        if book is None:
            print(f"{ticker}\t{price}\t-\t-\t-\t-\tOrder book unavailable")
            continue
        estimate = client.estimate_bond(ticker, price)
        if estimate is None:
            print(f"{ticker}\t{price}\t{book.bid}\t{book.ask}\t-\t-\tBond metrics unavailable")
            continue
        print(
            f"{ticker}\t"
            f"{price}\t"
            f"{book.bid}\t"
            f"{book.ask}\t"
            f"{estimate.tir}\t"
            f"{estimate.parity}"
        )

    logger.info("Test run completed")


if __name__ == "__main__":
    main()
