from __future__ import annotations

import logging

from models.bond_snapshot import BondSnapshot
from models.bond_opportunity import BondOpportunity

logger = logging.getLogger(__name__)


class OpportunityDetector:
    def evaluate(self, snapshot: BondSnapshot) -> BondOpportunity:
        score = 0
        reasons: list[str] = []

        # High yield
        if snapshot.tir > 10:
            score += 40
            reasons.append("high_yield")
        if snapshot.tir > 8:
            score += 20
            reasons.append("good_yield")

        # Discount parity
        if snapshot.parity < 80:
            score += 30
            reasons.append("deep_discount")
        elif snapshot.parity < 90:
            score += 15
            reasons.append("discount")

        # Tight spread
        spread = snapshot.spread()
        if spread < 0.01:
            score += 20
            reasons.append("tight_spread")
        elif spread < 0.02:
            score += 10
            reasons.append("acceptable_spread")

        # Liquidity
        if (snapshot.bid_size or 0) > 5000:
            score += 10
            reasons.append("good_liquidity")

        is_opportunity = score >= 60

        logger.debug(
            "Opportunity evaluation for %s: score=%s reasons=%s",
            snapshot.ticker,
            score,
            reasons,
        )

        return BondOpportunity(
            ticker=snapshot.ticker,
            score=score,
            is_opportunity=is_opportunity,
            tir=snapshot.tir,
            parity=snapshot.parity,
            spread=spread,
            reasons=reasons,
            snapshot=snapshot,
        )

