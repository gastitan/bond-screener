from __future__ import annotations

from market_alert.analysis.opportunity_detector import Opportunity
from .base import Notifier


class PrintNotifier:
    """
    Simple notifier that prints opportunities to stdout.
    Replace with email, SMS, or chat integrations as needed.
    """

    def send_opportunity(self, opportunity: Opportunity) -> None:
        print(f"[OPPORTUNITY] {opportunity.isin} - {opportunity.score:.3f}: {opportunity.reason}")

