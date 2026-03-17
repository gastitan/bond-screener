"""
Data access and aggregation layer for market information.

This package currently exposes the market collector used to build bond snapshots.
"""

from .market_collector import MarketCollector

__all__ = ["MarketCollector"]

