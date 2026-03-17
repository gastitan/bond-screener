from __future__ import annotations

import logging

from config.logging import configure_logging
from config.settings import settings
from broker.ppi_client import PPIBrokerClient
from data.market_collector import MarketCollector
from analysis.opportunity_detector import OpportunityDetector

logger = logging.getLogger(__name__)


def format_percentage(value: float) -> str:
    return f"{value:.1%}"


def main() -> None:
    configure_logging()

    broker = PPIBrokerClient()

    print(f"PPI key: {mask(settings.PPI_API_KEY)}")
    print(f"PPI Secret: {mask(settings.PPI_API_SECRET)}")

    broker.login()

    collector = MarketCollector(broker)
    detector = OpportunityDetector()

    print("Scanning bonds...\n")
    print("TICKER | TIR | PARITY | SPREAD | SCORE | STATUS")

    for ticker in settings.TICKERS_TO_MONITOR:
        snapshot = collector.collect_snapshot(ticker)

        if snapshot is None:
            logger.info("Skipping %s due to incomplete market data", ticker)
            print(f"{ticker} | - | - | - | - | unable to collect market data")
            continue

        opportunity = detector.evaluate(snapshot)

        status = "⚡ OPPORTUNITY" if opportunity.is_opportunity else ""

        tir_display = format_percentage(opportunity.tir / 100) if opportunity.tir > 1 else format_percentage(opportunity.tir)
        spread_display = format_percentage(opportunity.spread)

        print(
            f"{opportunity.ticker} | "
            f"{tir_display} | "
            f"{opportunity.parity:.0f} | "
            f"{spread_display} | "
            f"{opportunity.score} | "
            f"{status}"
        )

def mask(value: str):
    return value[:4] + "..." + value[-4:]

if __name__ == "__main__":
    main()

