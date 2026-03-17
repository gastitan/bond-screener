"""
Agent runner entrypoint for Bond Radar.

Supports --mode=scan (default) and --mode=trade. Skips execution when the market
is closed (BYMA calendar) to avoid unnecessary API calls.
"""
from __future__ import annotations

import argparse
import logging
import os
import sys
import time

from config.settings import settings
from broker.ppi_client import PPIBrokerClient
from data.market_collector import MarketCollector
from analysis.opportunity_detector import OpportunityDetector
from services import market_calendar

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

DEFAULT_POLL_INTERVAL_SEC = 300


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Bond Radar agent runner")
    parser.add_argument(
        "--mode",
        choices=("scan", "trade"),
        default="scan",
        help="Run in scan-only mode (default) or trade mode. Default is scan to prevent accidental trading.",
    )
    return parser.parse_args()


def _run_cycle(broker: PPIBrokerClient, collector: MarketCollector, detector: OpportunityDetector) -> None:
    """Execute one scan cycle over configured tickers."""
    for ticker in settings.TICKERS_TO_MONITOR:
        snapshot = collector.collect_snapshot(ticker)
        if snapshot is None:
            logger.warning("%s: unable to collect market data", ticker)
            continue
        opportunity = detector.evaluate(snapshot)
        if opportunity.is_opportunity:
            logger.info(
                "%s | TIR=%.1f%% parity=%.0f spread=%.2f%% score=%s ⚡ OPPORTUNITY",
                opportunity.ticker,
                opportunity.tir,
                opportunity.parity,
                opportunity.spread * 100,
                opportunity.score,
            )
        else:
            logger.debug(
                "%s | score=%s",
                opportunity.ticker,
                opportunity.score,
            )


def main() -> None:
    args = _parse_args()
    if args.mode == "trade":
        logger.warning("Trade mode is not yet implemented; running as scan-only.")

    poll_interval = int(os.environ.get("POLL_INTERVAL_SEC", DEFAULT_POLL_INTERVAL_SEC))
    logger.info("Starting agent runner mode=%s poll_interval=%ss", args.mode, poll_interval)

    broker = PPIBrokerClient()
    try:
        broker.login()
    except Exception as e:
        logger.exception("Broker login failed: %s", e)
        sys.exit(1)

    collector = MarketCollector(broker)
    detector = OpportunityDetector()

    while True:
        if not market_calendar.is_market_open():
            logger.info("Market closed. Skipping cycle.")
            time.sleep(poll_interval)
            continue

        try:
            _run_cycle(broker, collector, detector)
        except Exception as e:
            logger.exception("Cycle failed: %s", e)

        time.sleep(poll_interval)


if __name__ == "__main__":
    main()
