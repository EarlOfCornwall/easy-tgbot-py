"""Discovery and validation of bundled templates."""

from __future__ import annotations

import tomllib
from functools import lru_cache
from pathlib import Path

from pydantic import ValidationError

from easy_tgbot.core.errors import TemplateLoadError, TemplateNotFoundError
from easy_tgbot.core.models import TemplateSpec

TEMPLATE_MANIFEST = "template.toml"
TEMPLATE_PROJECT_DIR = "project"


def templates_dir() -> Path:
    """Directory that contains bundled templates."""
    return Path(__file__).resolve().parent.parent / "templates"


@lru_cache(maxsize=1)
def _load_templates() -> tuple[TemplateSpec, ...]:
    root = templates_dir()
    if not root.is_dir():
        raise TemplateLoadError(f"Templates directory is missing: {root}")

    templates: list[TemplateSpec] = []
    for directory in sorted(path for path in root.iterdir() if path.is_dir()):
        manifest = directory / TEMPLATE_MANIFEST
        if not manifest.is_file():
            continue
        try:
            data = tomllib.loads(manifest.read_text(encoding="utf-8"))
            template = TemplateSpec.model_validate(data)
        except (tomllib.TOMLDecodeError, ValidationError, OSError) as exc:
            raise TemplateLoadError(f"Invalid template manifest {manifest}: {exc}") from exc
        if template.id != directory.name:
            raise TemplateLoadError(
                f"Template id {template.id!r} does not match its directory {directory.name!r}."
            )
        if not (directory / TEMPLATE_PROJECT_DIR).is_dir():
            raise TemplateLoadError(f"Template {template.id!r} has no project/ directory.")
        templates.append(template)

    unique_ids = {template.id for template in templates}
    if len(unique_ids) != len(templates):
        raise TemplateLoadError("Duplicate template ids found.")
    return tuple(sorted(templates, key=lambda item: (item.order, item.id)))


def list_templates() -> list[TemplateSpec]:
    """Return all bundled templates ordered for display."""
    return list(_load_templates())


def get_template(template_id: str) -> TemplateSpec:
    """Return a template by id or raise :class:`TemplateNotFoundError`."""
    for template in _load_templates():
        if template.id == template_id:
            return template
    raise TemplateNotFoundError(template_id)


def get_template_dir(template_id: str) -> Path:
    """Return the bundled directory of a registered template."""
    template = get_template(template_id)
    return templates_dir() / template.id


def clear_registry_cache() -> None:
    """Clear the in-memory template cache (used by tests)."""
    _load_templates.cache_clear()
