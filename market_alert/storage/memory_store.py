from __future__ import annotations

from collections import defaultdict, deque
from typing import Any, Iterable

from .base import StorageBackend


class InMemoryStorage:
    """
    Simple in-memory storage, suitable for demos and tests.
    """

    def __init__(self, max_items_per_collection: int = 1000) -> None:
        self._data: dict[str, deque[Any]] = defaultdict(deque)
        self._max_items = max_items_per_collection

    def save_snapshots(self, *, collection: str, snapshots: Iterable[Any]) -> None:
        queue = self._data[collection]
        for snap in snapshots:
            queue.append(snap)
            if len(queue) > self._max_items:
                queue.popleft()

    def load_recent_snapshots(self, *, collection: str, limit: int = 100) -> list[Any]:
        queue = self._data.get(collection, deque())
        if limit <= 0:
            return list(queue)
        return list(queue)[-limit:]

