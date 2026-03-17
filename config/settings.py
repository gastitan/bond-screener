"""
Centralized configuration for Bond Radar / market-alert.

Uses pydantic_settings for typed config, validation, and fail-fast on missing env vars.
Env file is chosen from APP_ENV (e.g. APP_ENV=prod → .env.prod). If that file does not
exist, falls back to the first existing among .env, .env.dev, .env.test, .env.prod.
"""

import os
from pathlib import Path
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Respect APP_ENV when choosing which .env file to load (e.g. APP_ENV=prod → .env.prod)
_app_env = os.environ.get("APP_ENV", "dev").strip().lower()
_env_by_app_env = f".env.{_app_env}" if _app_env else ".env"
_ENV_CANDIDATES = (_env_by_app_env, ".env", ".env.dev", ".env.test", ".env.prod")
_ENV_FILE = next((p for p in _ENV_CANDIDATES if Path(p).exists()), ".env")


class Settings(BaseSettings):
    """Typed configuration loaded from environment and optional .env file.

    In containerized runs (Docker), credentials must be provided via environment
    variables only (e.g. --env-file .env); no .env file is copied into the image.
    """

    PPI_API_KEY: str  # From env: PPI_API_KEY
    PPI_API_SECRET: str  # From env: PPI_API_SECRET
    PPI_ACCOUNT_NUMBER: str = Field(alias="ACCOUNT_NUMBER", default="")
    PPI_SANDBOX: bool = True

    # Optional: environment name (e.g. dev, test, prod)
    APP_ENV: str = "dev"

    # Bond tickers to monitor (optional override via env as comma-separated)
    TICKERS_TO_MONITOR: List[str] = [
        "YMCJD",
        "YMCUD",
        "YMCXD",
        "YCAMD",
        "PN35D",
        "TTC9D",
        "TTCDD",
        "VSCRD",
        "GNCXD",
        "DNC7D",
        "MGCOD",
        "NPCAD",
        "AEC1D",
        "TSC3D",
        "ARC1D",
        "TLC1D",
        "TLCMD",
        "IRCFD",
        "CSKZD"
    ]

    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )


settings = Settings()
