from __future__ import annotations

import time
from typing import Iterable

from market_alert.analysis import BondAnalyzer, SimpleSpreadOpportunityDetector
from market_alert.broker import DemoBrokerAdapter
from market_alert.config import AppConfig
from market_alert.data import MarketDataCollector
from market_alert.notifications import PrintNotifier
from market_alert.storage import InMemoryStorage


class AppRunner:
    """
    High-level orchestrator that wires components together and runs the loop.
    """

    def __init__(self, config: AppConfig) -> None:
        self._config = config
        self._broker = DemoBrokerAdapter()
        self._collector = MarketDataCollector(self._broker)
        self._storage = InMemoryStorage()
        self._analyzer = BondAnalyzer()
        self._detector = SimpleSpreadOpportunityDetector()
        self._notifier = PrintNotifier()

    def _iteration(self) -> None:
        # 1. Collect snapshots
        snapshots = list(self._collector.collect_bond_snapshots())
        if not snapshots:
            return

        # 2. Store raw data
        self._storage.save_snapshots(collection="bond_snapshots", snapshots=snapshots)

        # 3. Load recent history and compute metrics
        history: Iterable = self._storage.load_recent_snapshots(
            collection="bond_snapshots", limit=100
        )
        metrics = self._analyzer.compute_metrics(history)

        # 4. Detect opportunities
        opportunities = self._detector.detect(metrics)

        # 5. Notify
        for opp in opportunities:
            self._notifier.send_opportunity(opp)

    def run_forever(self) -> None:
        interval = self._config.scheduler.poll_interval_seconds
        print(f"Starting AppRunner loop with interval={interval}s")
        while True:
            self._iteration()
            time.sleep(interval)

