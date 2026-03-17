from __future__ import annotations

from dataclasses import dataclass

from models.bond_snapshot import BondSnapshot


@dataclass
class BondOpportunity:
    ticker: str
    score: int
    is_opportunity: bool
    tir: float
    parity: float
    spread: float
    reasons: list[str]
    snapshot: BondSnapshot

