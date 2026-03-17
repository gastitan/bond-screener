from __future__ import annotations

from typing import Protocol, Iterable, Any


class StorageBackend(Protocol):
    """
    Storage abstraction for raw and processed data.
    """

    def save_snapshots(self, *, collection: str, snapshots: Iterable[Any]) -> None:
        ...

    def load_recent_snapshots(self, *, collection: str, limit: int = 100) -> list[Any]:
        ...

