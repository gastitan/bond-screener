"""
Typed market-related models used by the broker layer.
"""

from dataclasses import dataclass


@dataclass
class OrderBook:
    bid: float
    ask: float
    bid_size: float
    ask_size: float


@dataclass
class BondMetrics:
    tir: float
    parity: float
    duration: float
    technical_value: float

