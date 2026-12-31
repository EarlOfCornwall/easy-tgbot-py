"""Environment checks used by ``easy-tgbot doctor`` and the TUI home screen."""

from __future__ import annotations

import shutil
import subprocess
import sys
from dataclasses import dataclass
from typing import Literal

CheckStatus = Literal["ok", "warn", "fail"]


@dataclass(frozen=True)
class CheckResult:
    """Result of a single environment check."""

    id: str
    status: CheckStatus
    detail: str


def _command_output(args: list[str]) -> str | None:
    try:
        completed = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if completed.returncode != 0:
        return None
    first_line = (completed.stdout or completed.stderr).strip().splitlines()
    return first_line[0].strip() if first_line else ""


def _git_identity_ok() -> bool:
    if shutil.which("git") is None:
        return False
    return (
        _command_output(["git", "var", "GIT_AUTHOR_IDENT"]) is not None
        and _command_output(["git", "var", "GIT_COMMITTER_IDENT"]) is not None
    )


def check_environment() -> list[CheckResult]:
    """Inspect tools relevant for creating and running generated bots."""
    checks: list[CheckResult] = []

    python_version = ".".join(str(part) for part in sys.version_info[:3])
    checks.append(
        CheckResult(
            id="python",
            status="ok" if sys.version_info >= (3, 12) else "fail",
            detail=f"Python {python_version}",
        )
    )

    if (uv_path := shutil.which("uv")) is not None:
        uv_version = _command_output([uv_path, "--version"]) or "uv"
        checks.append(CheckResult(id="uv", status="ok", detail=uv_version))
    else:
        checks.append(CheckResult(id="uv", status="fail", detail="uv was not found in PATH"))

    if (git_path := shutil.which("git")) is not None:
        git_version = _command_output([git_path, "--version"]) or "git"
        checks.append(CheckResult(id="git", status="ok", detail=git_version))
        if _git_identity_ok():
            checks.append(
                CheckResult(id="git_identity", status="ok", detail="user.name and user.email are set")
            )
        else:
            checks.append(
                CheckResult(
                    id="git_identity",
                    status="warn",
                    detail="user.name / user.email are not configured",
                )
            )
    else:
        checks.append(CheckResult(id="git", status="warn", detail="git was not found in PATH"))
        checks.append(
            CheckResult(id="git_identity", status="warn", detail="Git is not installed")
        )

    if (docker_path := shutil.which("docker")) is not None:
        docker_version = _command_output([docker_path, "--version"]) or "docker"
        checks.append(CheckResult(id="docker", status="ok", detail=docker_version))
    else:
        checks.append(
            CheckResult(
                id="docker",
                status="warn",
                detail="docker was not found in PATH (optional)",
            )
        )

    if (compose_version := _command_output(["docker", "compose", "version"])) is not None:
        checks.append(CheckResult(id="docker_compose", status="ok", detail=compose_version))
    else:
        checks.append(
            CheckResult(
                id="docker_compose",
                status="warn",
                detail="Docker Compose is not available (optional)",
            )
        )

    return checks


def required_checks_pass(checks: list[CheckResult]) -> bool:
    """True when no required check failed."""
    return not any(check.status == "fail" for check in checks)
