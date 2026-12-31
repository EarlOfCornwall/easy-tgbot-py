"""Domain exceptions for easy-tgbot."""

from __future__ import annotations


class EasyTgBotError(Exception):
    """Base class for all errors raised by easy-tgbot."""


class TemplateNotFoundError(EasyTgBotError):
    """The requested template does not exist."""

    def __init__(self, template_id: str) -> None:
        self.template_id = template_id
        super().__init__(f"Unknown template: {template_id!r}")


class TemplateLoadError(EasyTgBotError):
    """A bundled template manifest is missing or invalid."""


class InvalidProjectError(EasyTgBotError):
    """The project request is invalid.

    ``code`` is a stable machine-readable identifier, ``field`` points to the
    offending input and ``message`` is an English developer-facing description.
    """

    def __init__(self, field: str, code: str, message: str) -> None:
        self.field = field
        self.code = code
        self.message = message
        super().__init__(message)


class GenerationError(EasyTgBotError):
    """The project could not be rendered or written."""
