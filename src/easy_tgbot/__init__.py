"""easy-tgbot — create production-ready Telegram bots in seconds."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

from easy_tgbot.core.doctor import CheckResult, check_environment
from easy_tgbot.core.errors import (
    EasyTgBotError,
    GenerationError,
    InvalidProjectError,
    TemplateLoadError,
    TemplateNotFoundError,
)
from easy_tgbot.core.generator import (
    ProgressCallback,
    create_project,
    generate_project,
)
from easy_tgbot.core.models import (
    ActionOutcome,
    GenerationEvent,
    GenerationResult,
    ProjectRequest,
)
from easy_tgbot.core.registry import get_template, list_templates
from easy_tgbot.locale import Locale

try:
    __version__ = version("easy-tgbot")
except PackageNotFoundError:  # pragma: no cover - only when running from a source tree
    __version__ = "0.0.0"

__all__ = [
    "ActionOutcome",
    "CheckResult",
    "EasyTgBotError",
    "GenerationError",
    "GenerationEvent",
    "GenerationResult",
    "InvalidProjectError",
    "Locale",
    "ProgressCallback",
    "ProjectRequest",
    "TemplateLoadError",
    "TemplateNotFoundError",
    "__version__",
    "check_environment",
    "create_project",
    "generate_project",
    "get_template",
    "list_templates",
]
