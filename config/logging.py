"""Structured logging configuration for the application."""

import logging
import os


def configure_logging() -> None:
    """Configure application logging with level from LOG_LEVEL (default INFO)."""
    level = os.getenv("LOG_LEVEL", "INFO").upper()

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
