"""Price normalization utilities for market data."""

from __future__ import annotations

import logging
from typing import Optional

logger = logging.getLogger(__name__)


def normalize_bond_price(raw_price: Optional[float]) -> Optional[float]:
    """Normalize bond price to percentage-of-par for the estimate_bonds API.

    PPI returns different scales:
    - Peso bonds (species O): raw in cents, e.g. 150500 -> 1505.00
    - USD bonds (species D): raw as price per VN1, e.g. 1.057 -> 105.7
    """
    if raw_price is None:
        return None

    # Peso bonds often returned in cents
    if raw_price > 1000:
        normalized_price = raw_price / 100
    # USD bonds returned as price per VN1
    elif raw_price < 10:
        normalized_price = raw_price * 100
    else:
        # already normalized
        normalized_price = raw_price

    logger.debug(
        "Price normalization: raw=%s normalized=%s",
        raw_price,
        normalized_price,
    )
    return normalized_price
