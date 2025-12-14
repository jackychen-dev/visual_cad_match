from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """App settings for local development.

    This POC keeps configuration minimal on purpose.
    """

    app_title: str = "Visual BOM Lookup API"
    cors_allow_origins: tuple[str, ...] = ("*",)


settings = Settings()


