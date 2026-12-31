"""Tests for the CLI interface."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
import tempfile
from pathlib import Path
from typer.testing import CliRunner

from easy_tgbot.cli import build_app
from easy_tgbot.core.errors import InvalidProjectError
from easy_tgbot.locale import detect_locale


def test_cli_help() -> None:
    """Test that CLI shows help."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Create production-ready Telegram bots in seconds" in result.output


def test_cli_templates_list() -> None:
    """Test that CLI lists templates."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    result = runner.invoke(app, ["templates", "list"])
    assert result.exit_code == 0
    assert "hello" in result.output
    assert "assistant" in result.output
    assert "production" in result.output
    assert "miniapp" in result.output


def test_cli_templates_show_json() -> None:
    """Test that CLI shows template details in JSON format."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    result = runner.invoke(app, ["templates", "show", "hello", "--json"])
    assert result.exit_code == 0
    
    data = json.loads(result.output)
    assert data["id"] == "hello"
    assert data["name"] == "Hello"
    assert data["difficulty"] == "starter"


def test_cli_doctor() -> None:
    """Test that CLI runs doctor check."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0
    assert "System Check" in result.output


def test_cli_doctor_json() -> None:
    """Test that CLI shows doctor check in JSON format."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    result = runner.invoke(app, ["doctor", "--json"])
    assert result.exit_code == 0
    
    data = json.loads(result.output)
    assert "ok" in data
    assert "checks" in data


def test_cli_new_dry_run() -> None:
    """Test that CLI creates a project in dry-run mode."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    with tempfile.TemporaryDirectory() as temp_dir:
        result = runner.invoke(app, ["new", temp_dir, "-t", "hello", "--dry-run"])
        assert result.exit_code == 0
        assert "Dry run" in result.output
        assert "Files to create" in result.output


def test_cli_new_invalid_template() -> None:
    """Test that CLI fails with invalid template."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    with tempfile.TemporaryDirectory() as temp_dir:
        result = runner.invoke(app, ["new", temp_dir, "-t", "invalid"])
        assert result.exit_code == 1
        assert "Unknown template" in result.output


def test_cli_new_invalid_option() -> None:
    """Test that CLI fails with invalid option."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    with tempfile.TemporaryDirectory() as temp_dir:
        result = runner.invoke(app, ["new", temp_dir, "-t", "hello", "-o", "invalid=value"])
        assert result.exit_code == 2
        assert "has no option" in result.output


def test_cli_new_invalid_language() -> None:
    """Test that CLI fails with invalid language."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    with tempfile.TemporaryDirectory() as temp_dir:
        result = runner.invoke(app, ["new", temp_dir, "-t", "hello", "-l", "invalid"])
        assert result.exit_code == 2
        assert "Invalid language" in result.output


def test_cli_version() -> None:
    """Test that CLI shows version."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "easy-tgbot" in result.output


def test_cli_templates_show_invalid() -> None:
    """Test that CLI fails with invalid template ID."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    result = runner.invoke(app, ["templates", "show", "invalid"])
    assert result.exit_code == 1
    assert "Unknown template" in result.output


def test_cli_new_existing_destination() -> None:
    """Test that CLI fails when destination exists and is not empty."""
    runner = CliRunner()
    app = build_app(detect_locale("en"))
    
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create a directory with a file in it
        test_dir = Path(temp_dir) / "test-bot"
        test_dir.mkdir()
        (test_dir / "existing_file.txt").write_text("This file already exists")
        
        result = runner.invoke(app, ["new", str(test_dir), "-t", "hello"])
        assert result.exit_code == 2
        assert "is not empty" in result.output