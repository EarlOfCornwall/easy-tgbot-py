"""Project generation pipeline: validate, render, write and post-actions."""

from __future__ import annotations

import os
import shlex
import shutil
import subprocess
import tempfile
from collections.abc import Callable, Mapping
from datetime import UTC, datetime
from pathlib import Path

from easy_tgbot.core.errors import GenerationError, InvalidProjectError
from easy_tgbot.core.models import (
    ActionName,
    ActionOutcome,
    ActionReason,
    ActionStatus,
    EventStatus,
    GenerationEvent,
    GenerationResult,
    ProjectRequest,
    Stage,
)
from easy_tgbot.core.registry import TEMPLATE_PROJECT_DIR, get_template_dir
from easy_tgbot.core.renderer import RenderedFile, render_project
from easy_tgbot.core.validation import ResolvedRequest, resolve_request
from easy_tgbot.locale import Locale

ProgressCallback = Callable[[GenerationEvent], None]

INSTALL_TIMEOUT_SECONDS = 900
COMMAND_TIMEOUT_SECONDS = 60
MAX_DETAIL_CHARS = 1500

GIT_IDENTITY_HINT = (
    "Git identity is not configured. Set user.name and user.email, then run "
    "`git add . && git commit -m \"chore: initial commit\"` manually."
)


def _emit(
    callback: ProgressCallback | None,
    stage: Stage,
    status: EventStatus,
    detail: str | None = None,
) -> None:
    if callback is not None:
        callback(GenerationEvent(stage=stage, status=status, detail=detail))


def _trim_detail(output: str) -> str:
    text = output.strip()
    if len(text) <= MAX_DETAIL_CHARS:
        return text
    return "…" + text[-MAX_DETAIL_CHARS:]


def _run(args: list[str], cwd: Path, timeout: int) -> subprocess.CompletedProcess[str] | None:
    try:
        return subprocess.run(
            args,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None


def _failure_detail(completed: subprocess.CompletedProcess[str] | None) -> str:
    if completed is None:
        return "Command could not be started or timed out."
    return _trim_detail(completed.stderr or completed.stdout or f"Exit code {completed.returncode}")


def build_context(resolved: ResolvedRequest) -> dict[str, object]:
    """Build the Jinja2 rendering context for a resolved request."""
    return {
        "template": resolved.template,
        "project_name": resolved.project_name,
        "package_name": resolved.package_name,
        "distribution_name": resolved.package_name.replace("_", "-"),
        "project_slug": resolved.package_name.replace("_", "-"),
        "description": resolved.description,
        "language": resolved.language,
        "default_locale": resolved.language,
        "author": f"{resolved.project_name} contributors",
        "year": datetime.now(UTC).year,
        "options": dict(resolved.options),
        "docker": resolved.template.runtime == "docker",
    }


def build_next_steps(resolved: ResolvedRequest, *, installed: bool) -> list[str]:
    """Shell commands that take the generated project from zero to running."""
    steps = [f"cd {shlex.quote(str(resolved.destination))}"]
    if resolved.template.runtime == "docker":
        steps.append("docker compose up --build")
        return steps

    if not installed:
        steps.append("uv sync --locked")
    steps.append(f"uv run {resolved.package_name}")
    return steps


def _write_project(destination: Path, files: list[RenderedFile]) -> None:
    parent = destination.parent
    staging: Path | None = None
    try:
        parent.mkdir(parents=True, exist_ok=True)
        staging = Path(tempfile.mkdtemp(prefix=f".{destination.name}.", dir=parent))
        for item in files:
            target = staging / item.path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(item.content)
        if destination.exists():
            # Validation guarantees that an existing destination is an empty directory.
            destination.rmdir()
        os.replace(staging, destination)
        staging = None
    except OSError as exc:
        raise GenerationError(f"Could not write project to {destination}: {exc}") from exc
    finally:
        if staging is not None:
            shutil.rmtree(staging, ignore_errors=True)


def _record(
    actions: list[ActionOutcome],
    warnings: list[str],
    callback: ProgressCallback | None,
    *,
    action: ActionName,
    stage: Stage,
    status: ActionStatus,
    reason: ActionReason = "ok",
    detail: str | None = None,
    warning: str | None = None,
) -> ActionOutcome:
    outcome = ActionOutcome(action=action, status=status, reason=reason, detail=detail)
    actions.append(outcome)
    if warning:
        warnings.append(warning)
    _emit(callback, stage, status, detail)
    return outcome


def _has_git_identity(repo: Path) -> bool:
    for variable in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
        completed = _run(["git", "var", variable], repo, COMMAND_TIMEOUT_SECONDS)
        if completed is None or completed.returncode != 0:
            return False
    return True


def _git_init(
    destination: Path,
    actions: list[ActionOutcome],
    warnings: list[str],
    callback: ProgressCallback | None,
) -> bool:
    _emit(callback, "git_init", "started")
    if shutil.which("git") is None:
        _record(
            actions,
            warnings,
            callback,
            action="git_init",
            stage="git_init",
            status="failed",
            reason="not_found",
            detail="git executable not found",
            warning="git is not installed; the repository was not initialised.",
        )
        return False

    completed = _run(["git", "init", "-b", "main"], destination, COMMAND_TIMEOUT_SECONDS)
    if completed is None or completed.returncode != 0:
        _record(
            actions,
            warnings,
            callback,
            action="git_init",
            stage="git_init",
            status="failed",
            reason="failed",
            detail=_failure_detail(completed),
            warning="git init failed; the project files were generated without a repository.",
        )
        return False

    _record(actions, warnings, callback, action="git_init", stage="git_init", status="succeeded")
    return True


def _install_dependencies(
    destination: Path,
    actions: list[ActionOutcome],
    warnings: list[str],
    callback: ProgressCallback | None,
) -> bool:
    _emit(callback, "install", "started")
    if shutil.which("uv") is None:
        _record(
            actions,
            warnings,
            callback,
            action="install",
            stage="install",
            status="failed",
            reason="not_found",
            detail="uv executable not found",
            warning="uv is not installed; dependencies were not installed. Install uv and run "
            "`uv sync --locked` inside the project.",
        )
        return False

    completed = _run(
        ["uv", "sync", "--no-progress"], destination, INSTALL_TIMEOUT_SECONDS
    )
    if completed is None or completed.returncode != 0:
        _record(
            actions,
            warnings,
            callback,
            action="install",
            stage="install",
            status="failed",
            reason="failed",
            detail=_failure_detail(completed),
            warning="Dependency installation failed. Run `uv sync --locked` inside the project "
            "to see the full error.",
        )
        return False

    _record(actions, warnings, callback, action="install", stage="install", status="succeeded")
    return True


def _git_commit(
    destination: Path,
    actions: list[ActionOutcome],
    warnings: list[str],
    callback: ProgressCallback | None,
) -> None:
    _emit(callback, "git_commit", "started")
    if not _has_git_identity(destination):
        _record(
            actions,
            warnings,
            callback,
            action="git_commit",
            stage="git_commit",
            status="skipped",
            reason="identity_missing",
            detail="Git identity is not configured",
            warning=GIT_IDENTITY_HINT,
        )
        return

    add = _run(["git", "add", "-A"], destination, COMMAND_TIMEOUT_SECONDS)
    if add is None or add.returncode != 0:
        _record(
            actions,
            warnings,
            callback,
            action="git_commit",
            stage="git_commit",
            status="failed",
            reason="failed",
            detail=_failure_detail(add),
            warning="git add failed; the initial commit was not created.",
        )
        return

    staged = _run(["git", "diff", "--cached", "--quiet"], destination, COMMAND_TIMEOUT_SECONDS)
    if staged is not None and staged.returncode == 0:
        _record(
            actions,
            warnings,
            callback,
            action="git_commit",
            stage="git_commit",
            status="skipped",
            reason="no_changes",
            detail="Nothing to commit",
        )
        return

    commit = _run(
        ["git", "commit", "--no-gpg-sign", "-m", "chore: initial commit"],
        destination,
        COMMAND_TIMEOUT_SECONDS,
    )
    if commit is None or commit.returncode != 0:
        _record(
            actions,
            warnings,
            callback,
            action="git_commit",
            stage="git_commit",
            status="failed",
            reason="failed",
            detail=_failure_detail(commit),
            warning="The initial git commit failed; commit the generated files manually.",
        )
        return

    head = _run(["git", "rev-parse", "--short", "HEAD"], destination, COMMAND_TIMEOUT_SECONDS)
    commit_hash = head.stdout.strip() if head is not None and head.returncode == 0 else None
    _record(
        actions,
        warnings,
        callback,
        action="git_commit",
        stage="git_commit",
        status="succeeded",
        detail=commit_hash,
    )


def generate_project(
    request: ProjectRequest,
    *,
    on_event: ProgressCallback | None = None,
) -> GenerationResult:
    """Generate a project from a validated request model."""
    _emit(on_event, "validate", "started")
    try:
        resolved = resolve_request(request)
    except InvalidProjectError as exc:
        _emit(on_event, "validate", "failed", exc.message)
        raise
    _emit(on_event, "validate", "succeeded")

    _emit(on_event, "render", "started")
    try:
        project_dir = get_template_dir(resolved.template.id) / TEMPLATE_PROJECT_DIR
        files = render_project(project_dir, build_context(resolved))
    except GenerationError as exc:
        _emit(on_event, "render", "failed", str(exc))
        raise
    _emit(on_event, "render", "succeeded", f"{len(files)} files")

    actions: list[ActionOutcome] = []
    warnings: list[str] = []

    if resolved.dry_run:
        _emit(on_event, "done", "info", "dry run: no files were written")
        return GenerationResult(
            template=resolved.template.id,
            destination=resolved.destination,
            project_name=resolved.project_name,
            package_name=resolved.package_name,
            description=resolved.description,
            language=resolved.language,
            files=[item.path for item in files],
            actions=[],
            warnings=[],
            next_steps=build_next_steps(resolved, installed=False),
            dry_run=True,
        )

    _emit(on_event, "write", "started")
    try:
        _write_project(resolved.destination, files)
    except GenerationError as exc:
        _emit(on_event, "write", "failed", str(exc))
        raise
    _emit(on_event, "write", "succeeded", str(resolved.destination))

    git_initialised = False
    if resolved.git:
        git_initialised = _git_init(
            resolved.destination, actions, warnings, on_event
        )
    else:
        _emit(on_event, "git_init", "skipped", "disabled")

    installed = False
    if resolved.install:
        installed = _install_dependencies(
            resolved.destination, actions, warnings, on_event
        )
    else:
        _emit(on_event, "install", "skipped", "disabled")

    if resolved.git and git_initialised:
        _git_commit(resolved.destination, actions, warnings, on_event)
    elif resolved.git:
        _emit(on_event, "git_commit", "skipped", "git init failed")
    else:
        _emit(on_event, "git_commit", "skipped", "disabled")

    _emit(on_event, "done", "succeeded", str(resolved.destination))
    return GenerationResult(
        template=resolved.template.id,
        destination=resolved.destination,
        project_name=resolved.project_name,
        package_name=resolved.package_name,
        description=resolved.description,
        language=resolved.language,
        files=[item.path for item in files],
        actions=actions,
        warnings=warnings,
        next_steps=build_next_steps(resolved, installed=installed),
        dry_run=False,
    )


def create_project(
    template: str,
    destination: str | Path,
    *,
    project_name: str | None = None,
    package_name: str | None = None,
    description: str | None = None,
    language: Locale | None = None,
    options: Mapping[str, bool | str] | None = None,
    git: bool = True,
    install: bool = False,
    dry_run: bool = False,
    on_event: ProgressCallback | None = None,
) -> GenerationResult:
    """Generate a Telegram bot project.

    This is the main public Python API. It never overwrites a non-empty
    directory and never contacts Telegram or any other network service unless
    ``install=True`` (which runs ``uv sync``).

    Args:
        template: Identifier of a bundled template, e.g. ``"hello"``.
        destination: Directory for the new project. Relative paths are resolved
            against the current working directory.
        project_name: Human-readable project name. Derived from the destination
            when omitted.
        package_name: Importable Python package name. Derived from the
            destination when omitted.
        description: Short project description. Defaults to the template tagline.
        language: Default bot/README language (``"en"`` or ``"ru"``).
        options: Values for template-specific options declared in its manifest.
        git: Initialise a git repository and create an initial commit when a Git
            identity is configured.
        install: Run ``uv sync`` after generating the files.
        dry_run: Validate and render in memory without writing anything.
        on_event: Optional callback receiving structured progress events.

    Returns:
        A :class:`GenerationResult` with generated files, action outcomes,
        warnings and copy-pasteable next steps.
    """
    request = ProjectRequest(
        template=template,
        destination=Path(destination),
        project_name=project_name,
        package_name=package_name,
        description=description,
        language=language,
        options=dict(options or {}),
        git=git,
        install=install,
        dry_run=dry_run,
    )
    return generate_project(request, on_event=on_event)
