"""Validation and default resolution for project requests."""

from __future__ import annotations

import keyword
import os
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from easy_tgbot.core.errors import InvalidProjectError
from easy_tgbot.core.models import OptionSpec, OptionValue, ProjectRequest, TemplateSpec
from easy_tgbot.core.registry import get_template
from easy_tgbot.locale import Locale

MAX_PROJECT_NAME = 80
MAX_DESCRIPTION = 200
MAX_PACKAGE_NAME = 40
_PACKAGE_RE = re.compile(r"^[a-z_][a-z0-9_]*$")

# Names that would clash with the standard library or with dependencies used
# by the generated templates. Derived package names get a ``_bot`` suffix;
# explicitly supplied ones are rejected.
RESERVED_PACKAGE_NAMES = frozenset(sys.stdlib_module_names) | frozenset(
    {
        "aiogram",
        "aiogram_i18n",
        "alembic",
        "arq",
        "asyncpg",
        "fastapi",
        "fluent_compiler",
        "httpx",
        "pydantic",
        "pydantic_settings",
        "pytest",
        "redis",
        "ruff",
        "sqlalchemy",
        "starlette",
        "uvicorn",
    }
)


@dataclass(frozen=True)
class ResolvedRequest:
    """A validated request with all defaults filled in."""

    template: TemplateSpec
    destination: Path
    project_name: str
    package_name: str
    description: str
    language: Locale
    options: dict[str, OptionValue]
    git: bool
    install: bool
    dry_run: bool


def default_package_name(destination: Path) -> str:
    """Derive a safe importable package name from the destination directory."""
    raw = unicodedata.normalize("NFKD", destination.name).encode("ascii", "ignore").decode()
    name = re.sub(r"[^a-z0-9]+", "_", raw.lower()).strip("_") or "bot"
    if name[0].isdigit():
        name = f"bot_{name}"
    if name in RESERVED_PACKAGE_NAMES:
        name = f"{name}_bot"
    return name[:MAX_PACKAGE_NAME].rstrip("_") or "bot"


def default_project_name(destination: Path) -> str:
    """Turn a directory name into a readable default project name."""
    words = [word for word in re.split(r"[-_\s]+", destination.name.strip()) if word]
    if not words:
        return "My Bot"
    return " ".join(word[:1].upper() + word[1:] for word in words)[:MAX_PROJECT_NAME]


def _has_control_chars(value: str) -> bool:
    return any(ord(char) < 32 or ord(char) == 127 for char in value)


def validate_project_name(value: str) -> str:
    name = value.strip()
    if not name:
        raise InvalidProjectError("project_name", "name_required", "Project name is required.")
    if len(name) > MAX_PROJECT_NAME:
        raise InvalidProjectError(
            "project_name",
            "name_too_long",
            f"Project name must be at most {MAX_PROJECT_NAME} characters.",
        )
    if _has_control_chars(name):
        raise InvalidProjectError(
            "project_name",
            "name_control_chars",
            "Project name must be a single line without control characters.",
        )
    return name


def validate_description(value: str) -> str:
    description = value.strip()
    if not description:
        raise InvalidProjectError(
            "description", "description_required", "Project description is required."
        )
    if len(description) > MAX_DESCRIPTION:
        raise InvalidProjectError(
            "description",
            "description_too_long",
            f"Project description must be at most {MAX_DESCRIPTION} characters.",
        )
    if _has_control_chars(description):
        raise InvalidProjectError(
            "description",
            "description_control_chars",
            "Project description must be a single line without control characters.",
        )
    return description


def validate_package_name(value: str) -> str:
    package = value.strip()
    if not package:
        raise InvalidProjectError("package_name", "package_required", "Package name is required.")
    if len(package) > MAX_PACKAGE_NAME:
        raise InvalidProjectError(
            "package_name",
            "package_too_long",
            f"Package name must be at most {MAX_PACKAGE_NAME} characters.",
        )
    if not _PACKAGE_RE.fullmatch(package):
        raise InvalidProjectError(
            "package_name",
            "package_invalid",
            "Package name must be snake_case: lowercase letters, digits and underscores, "
            "starting with a letter or underscore.",
        )
    if keyword.iskeyword(package):
        raise InvalidProjectError(
            "package_name",
            "package_reserved",
            f"Package name {package!r} is a Python keyword. Choose another one.",
        )
    if package in RESERVED_PACKAGE_NAMES:
        raise InvalidProjectError(
            "package_name",
            "package_reserved",
            f"Package name {package!r} conflicts with Python or a template dependency. "
            "Choose another one.",
        )
    return package


def resolve_destination(value: Path) -> Path:
    destination = value.expanduser()
    if not destination.is_absolute():
        destination = Path.cwd() / destination
    # abspath normalises ``..`` without following a symlink in the final part.
    return Path(os.path.abspath(destination))


def check_destination_available(destination: Path) -> None:
    if destination.is_symlink():
        raise InvalidProjectError(
            "destination",
            "destination_is_file",
            "Destination is a symbolic link. Choose a regular directory.",
        )
    if not destination.exists():
        return
    if not destination.is_dir():
        raise InvalidProjectError(
            "destination", "destination_is_file", "Destination exists and is not a directory."
        )
    try:
        next(destination.iterdir())
    except StopIteration:
        return
    raise InvalidProjectError(
        "destination",
        "destination_not_empty",
        f"Destination {destination} already exists and is not empty. Choose another directory.",
    )


def _resolve_options(
    template: TemplateSpec, submitted: dict[str, OptionValue]
) -> dict[str, OptionValue]:
    specs: dict[str, OptionSpec] = {option.key: option for option in template.options}
    for key in submitted:
        if key not in specs:
            raise InvalidProjectError(
                "options",
                "option_unknown",
                f"Template {template.id!r} has no option {key!r}.",
            )

    resolved: dict[str, OptionValue] = {}
    for option in template.options:
        value: OptionValue = submitted.get(option.key, option.resolved_default())
        active = option.when_key is None or resolved.get(option.when_key) == option.when_equals
        if not active:
            value = option.resolved_default()

        if option.type == "bool":
            if not isinstance(value, bool):
                raise InvalidProjectError(
                    "options",
                    "option_invalid",
                    f"Option {option.key!r} expects true or false.",
                )
        elif option.type == "choice":
            allowed = [choice.value for choice in option.choices]
            if not isinstance(value, str) or value not in allowed:
                raise InvalidProjectError(
                    "options",
                    "option_invalid",
                    f"Option {option.key!r} must be one of: {', '.join(allowed)}.",
                )
        else:
            if not isinstance(value, str):
                raise InvalidProjectError(
                    "options", "option_invalid", f"Option {option.key!r} expects text."
                )
            if len(value) > 200 or _has_control_chars(value):
                raise InvalidProjectError(
                    "options",
                    "option_invalid",
                    f"Option {option.key!r} must be at most 200 characters, single line.",
                )
            value = value.strip()
        resolved[option.key] = value
    return resolved


def resolve_request(
    request: ProjectRequest,
    *,
    check_destination: bool = True,
) -> ResolvedRequest:
    """Validate a request and fill defaults. Raises :class:`InvalidProjectError`."""
    template = get_template(request.template)
    destination = resolve_destination(request.destination)
    language: Locale = request.language or "en"

    raw_name = request.project_name if request.project_name is not None else default_project_name(destination)
    project_name = validate_project_name(raw_name)

    raw_package = (
        request.package_name
        if request.package_name is not None
        else default_package_name(destination)
    )
    package_name = validate_package_name(raw_package)

    raw_description = (
        request.description
        if request.description is not None
        else template.tagline.get(language)
    )
    description = validate_description(raw_description)

    options = _resolve_options(template, request.options)

    if check_destination:
        check_destination_available(destination)

    return ResolvedRequest(
        template=template,
        destination=destination,
        project_name=project_name,
        package_name=package_name,
        description=description,
        language=language,
        options=options,
        git=request.git,
        install=request.install,
        dry_run=request.dry_run,
    )
