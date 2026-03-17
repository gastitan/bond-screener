from __future__ import annotations

from market_alert.config import load_config
from market_alert.scheduling import AppRunner


def main() -> None:
    config = load_config()
    runner = AppRunner(config)
    runner.run_forever()


if __name__ == "__main__":
    main()

