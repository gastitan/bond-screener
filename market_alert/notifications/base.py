from __future__ import annotations

from typing import Protocol

from market_alert.analysis.opportunity_detector import Opportunity


class Notifier(Protocol):
    """
    Abstract notification service.
    """

    def send_opportunity(self, opportunity: Opportunity) -> None:
        ...

