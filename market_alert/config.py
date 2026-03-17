from dataclasses import dataclass, field
from typing import Literal


@dataclass
class BrokerConfig:
    name: str = "demo"
    base_url: str | None = None
    api_key: str | None = None


@dataclass
class StorageConfig:
    backend: Literal["memory", "file", "db"] = "memory"
    dsn: str | None = None


@dataclass
class NotificationConfig:
    email_from: str | None = None
    email_to: list[str] | None = None


@dataclass
class SchedulerConfig:
    poll_interval_seconds: int = 60


@dataclass
class AppConfig:
    broker: BrokerConfig = field(default_factory=BrokerConfig)
    storage: StorageConfig = field(default_factory=StorageConfig)
    notifications: NotificationConfig = field(default_factory=NotificationConfig)
    scheduler: SchedulerConfig = field(default_factory=SchedulerConfig)


def load_config() -> AppConfig:
    """
    Placeholder for config loading (env, files, etc.).
    For now returns defaults suitable for a demo run.
    """
    return AppConfig()

