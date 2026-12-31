"""Locale detection shared by the CLI and the TUI."""

from __future__ import annotations

import os
from collections.abc import Mapping
from typing import Literal

Locale = Literal["en", "ru"]

SUPPORTED_LOCALES: tuple[Locale, ...] = ("en", "ru")
DEFAULT_LOCALE: Locale = "en"
ENV_VAR = "EASY_TGBOT_LANG"

LOCALE_NAMES: dict[Locale, str] = {"en": "English", "ru": "Русский"}


def normalize_locale(value: str | None) -> Locale | None:
    """Return a supported locale for ``value`` or ``None`` if it is unknown."""
    if not value:
        return None
    normalized = value.strip().lower().replace("_", "-")
    if normalized.startswith("ru"):
        return "ru"
    if normalized.startswith("en"):
        return "en"
    return None


def detect_locale(
    explicit: str | None = None,
    *,
    env: Mapping[str, str] | None = None,
) -> Locale:
    """Resolve the interface language.

    Precedence: explicit value, ``EASY_TGBOT_LANG``, then the system locale.
    Unknown values are ignored and fall back to English.
    """
    if (locale := normalize_locale(explicit)) is not None:
        return locale

    environment = os.environ if env is None else env
    if (locale := normalize_locale(environment.get(ENV_VAR))) is not None:
        return locale

    for name in ("LC_ALL", "LC_MESSAGES", "LANG"):
        if (locale := normalize_locale(environment.get(name))) is not None:
            return locale

    return DEFAULT_LOCALE


def parse_locale(value: str) -> Locale:
    """Parse an explicit language option and raise ``ValueError`` when invalid."""
    locale = normalize_locale(value)
    if locale is None:
        supported = ", ".join(SUPPORTED_LOCALES)
        raise ValueError(f"Unsupported language {value!r}. Choose one of: {supported}.")
    return locale
