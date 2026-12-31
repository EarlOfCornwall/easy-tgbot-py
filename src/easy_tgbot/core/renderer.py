"""Jinja2 rendering of bundled template trees."""

from __future__ import annotations

import json
import shlex
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

from jinja2 import Environment, FileSystemLoader, StrictUndefined, TemplateError

from easy_tgbot.core.errors import GenerationError

JINJA_SUFFIX = ".jinja"
_IGNORED_NAMES = {".DS_Store", "__pycache__"}


@dataclass(frozen=True)
class RenderedFile:
    """A single planned output file."""

    path: str
    content: bytes
    rendered: bool = True


def _py_string(value: object) -> str:
    return repr(str(value))


def _json_string(value: object) -> str:
    return json.dumps(str(value), ensure_ascii=False)


def _shell_quote(value: object) -> str:
    return shlex.quote(str(value))


def build_environment(project_dir: Path) -> Environment:
    """Create the restricted Jinja2 environment used for project templates."""
    env = Environment(
        loader=FileSystemLoader(str(project_dir)),
        undefined=StrictUndefined,
        autoescape=False,
        keep_trailing_newline=True,
    )
    env.filters.update(
        {
            "py_str": _py_string,
            "toml_str": _json_string,
            "json_str": _json_string,
            "shell_quote": _shell_quote,
        }
    )
    return env


def _validate_output_path(path: str, source: Path) -> str:
    if "\x00" in path or "\\" in path:
        raise GenerationError(f"Unsafe output path generated from {source.name!r}: {path!r}")
    pure = PurePosixPath(path)
    if pure.is_absolute() or any(part in {"", ".", ".."} for part in pure.parts):
        raise GenerationError(f"Unsafe output path generated from {source.name!r}: {path!r}")
    if not pure.parts:
        raise GenerationError(f"Empty output path generated from {source.name!r}.")
    return pure.as_posix()


def _iter_files(project_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(project_dir.rglob("*")):
        if any(part in _IGNORED_NAMES for part in path.parts):
            continue
        if path.is_file():
            files.append(path)
    return files


def render_project(
    project_dir: Path,
    context: dict[str, Any],
) -> list[RenderedFile]:
    """Render every file of a template tree in memory.

    Files ending with ``.jinja`` are rendered and lose the suffix; other files
    are copied byte-for-byte. The rendered path itself may contain Jinja
    expressions (for example ``src/{{ package_name }}/...``).
    """
    env = build_environment(project_dir)
    rendered: dict[str, RenderedFile] = {}

    for source in _iter_files(project_dir):
        relative = source.relative_to(project_dir).as_posix()
        source_name = relative
        try:
            is_template = relative.endswith(JINJA_SUFFIX)
            raw_path = relative[: -len(JINJA_SUFFIX)] if is_template else relative
            # Directory names such as src/{{ package_name }}/ are rendered for
            # binary/raw files too, not only for *.jinja files.
            rendered_path = env.from_string(raw_path).render(context)
            output_path = _validate_output_path(rendered_path, source)
            if is_template:
                template = env.get_template(relative)
                text = template.render(context)
                content = text.encode("utf-8")
                rendered_flag = True
            else:
                content = source.read_bytes()
                rendered_flag = False
        except GenerationError:
            raise
        except (TemplateError, OSError, UnicodeError) as exc:
            raise GenerationError(f"Failed to render template file {source_name!r}: {exc}") from exc

        if output_path in rendered:
            raise GenerationError(
                f"Template produces duplicate output path {output_path!r} "
                f"(from {source_name!r} and {rendered[output_path].path!r})."
            )
        rendered[output_path] = RenderedFile(
            path=output_path, content=content, rendered=rendered_flag
        )

    if not rendered:
        raise GenerationError(f"Template directory is empty: {project_dir}")

    return [rendered[path] for path in sorted(rendered)]
