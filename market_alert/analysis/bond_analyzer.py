from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from market_alert.data import BondSnapshot


@dataclass
class BondMetrics:
    isin: str
    last_mid: float
    moving_average_mid: float


class BondAnalyzer:
    """
    Performs simple analytics on bond price time series.
    This is intentionally minimal and can be extended with more metrics or AI models.
    """

    def compute_metrics(self, snapshots: Iterable[BondSnapshot]) -> list[BondMetrics]:
        grouped: dict[str, list[BondSnapshot]] = {}
        for snap in snapshots:
            grouped.setdefault(snap.isin, []).append(snap)

        metrics_list: list[BondMetrics] = []
        for isin, snaps in grouped.items():
            if not snaps:
                continue
            snaps_sorted = sorted(snaps, key=lambda s: s.timestamp)
            last_mid = snaps_sorted[-1].mid
            avg_mid = sum(s.mid for s in snaps_sorted) / len(snaps_sorted)
            metrics_list.append(
                BondMetrics(
                    isin=isin,
                    last_mid=last_mid,
                    moving_average_mid=avg_mid,
                )
            )

        return metrics_list

