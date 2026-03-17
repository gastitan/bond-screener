"""
Market calendar for BYMA (Buenos Aires) trading hours and holidays.

Initially checks weekday and time window; can later integrate PPI configuration
or a holiday API for local holidays.
"""
from __future__ import annotations

import logging
from datetime import datetime, time
from zoneinfo import ZoneInfo

logger = logging.getLogger(__name__)

# BYMA (Bolsas y Mercados Argentinos) trading hours, Argentina/Buenos_Aires
MARKET_OPEN = time(11, 0)
MARKET_CLOSE = time(17, 0)
MARKET_TIMEZONE = ZoneInfo("America/Argentina/Buenos_Aires")

# TODO: integrate PPI configuration or holiday API for local holidays
# _HOLIDAYS: set of dates or API client


def is_market_open() -> bool:
    """
    Returns True if current time is inside BYMA trading hours
    and the day is not a local holiday.

    Currently checks:
    - Weekday (Monday=0 .. Friday=4); weekend returns False.
    - Time between 11:00 and 17:00 (Buenos Aires).

    Later: integrate PPI configuration / holiday API for local holidays.
    """
    now = datetime.now(MARKET_TIMEZONE)
    if now.weekday() >= 5:  # Saturday=5, Sunday=6
        logger.debug("Market closed: weekend (%s)", now.strftime("%A"))
        return False
    if not (MARKET_OPEN <= now.time() < MARKET_CLOSE):
        logger.debug(
            "Market closed: outside hours (current %s, window %s–%s)",
            now.strftime("%H:%M"),
            MARKET_OPEN.strftime("%H:%M"),
            MARKET_CLOSE.strftime("%H:%M"),
        )
        return False
    # TODO: if _HOLIDAYS or API available: check now.date() not in _HOLIDAYS
    return True
