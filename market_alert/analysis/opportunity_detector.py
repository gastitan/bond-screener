from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, Iterable

from .bond_analyzer import BondMetrics


@dataclass
class Opportunity:
    isin: str
    score: float
    reason: str


class OpportunityDetector(Protocol):
    """
    Strategy interface for detecting trade or alert opportunities.

    AI agents can implement this protocol to plug into the system.
    """

    def detect(self, metrics: Iterable[BondMetrics]) -> list[Opportunity]:
        ...


class SimpleSpreadOpportunityDetector:
    """
    Very basic detector that flags bonds whose last price
    deviates significantly from a moving average.
    """

    def __init__(self, threshold: float = 0.5) -> None:
        self._threshold = threshold

    def detect(self, metrics: Iterable[BondMetrics]) -> list[Opportunity]:
        results: list[Opportunity] = []
        for m in metrics:
            if m.moving_average_mid == 0:
                continue
            deviation = (m.last_mid - m.moving_average_mid) / m.moving_average_mid
            if abs(deviation) >= self._threshold:
                results.append(
                    Opportunity(
                        isin=m.isin,
                        score=abs(deviation),
                        reason=f"Price deviation {deviation:.2%} from moving average",
                    )
                )
        return results

