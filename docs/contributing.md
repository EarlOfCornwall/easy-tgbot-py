# Contributing to easy-tgbot

We welcome contributions to easy-tgbot! This document provides guidelines for contributing to the project.

## Table of Contents

- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Code Style](#code-style)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)
- [Reporting Issues](#reporting-issues)
- [Feature Requests](#feature-requests)
- [Development Guidelines](#development-guidelines)

## Getting Started

### Prerequisites

- Python 3.12 or higher
- [uv](https://github.com/astral-sh/uv) - fast Python package manager
- Git
- Basic knowledge of aiogram and Telegram bots

### First-Time Contributors

1. Fork the repository on GitHub
2. Clone your fork locally
3. Set up your development environment
4. Make your changes
5. Submit a pull request

## Development Setup

### 1. Clone the Repository

```bash
git clone https://github.com/EarlOfCornwall/easy-tgbot-py.git
cd easy-tgbot-py
```

### 2. Set Up Development Environment

```bash
# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install development dependencies
uv sync --all-extras --dev

# Install pre-commit hooks
uv run pre-commit install
```

### 3. Verify Setup

```bash
# Run tests
uv run pytest

# Check code quality
uv run ruff check src/easy_tgbot
uv run ty check src/easy_tgbot

# Build the package
uv run python -m build
```

## Code Style

### Python Code

We follow [PEP 8](https://peps.python.org/pep-0008/) with some additional guidelines:

- Use ruff for linting and formatting
- Type hints are required for all public APIs
- Maximum line length: 88 characters
- Use Black-compatible formatting

### Code Formatting

```bash
# Format code
uv run ruff format src/easy_tgbot

# Check formatting
uv run ruff format --check src/easy_tgbot
```

### Type Checking

```bash
# Run type checking
uv run ty check src/easy_tgbot
```

### Documentation

- All public APIs must have docstrings
- Use Google-style docstrings
- Include examples for complex functions
- Document template options and CLI commands

## Testing

### Test Structure

```
tests/
├── test_cli.py          # CLI tests
├── test_tui.py          # TUI tests
├── test_core/           # Core functionality tests
│   ├── test_generator.py
│   ├── test_renderer.py
│   └── test_validation.py
└── templates/           # Template-specific tests
    ├── test_hello.py
    ├── test_assistant.py
    ├── test_production.py
    └── test_miniapp.py
```

### Writing Tests

#### Unit Tests

```python
# tests/test_core/test_generator.py
import pytest
from pathlib import Path

from easy_tgbot.core.generator import create_project
from easy_tgbot.core.models import ProjectRequest

def test_create_project_success():
    with pytest.raises(InvalidProjectError):
        create_project(
            template="nonexistent",
            destination=Path("/tmp/test"),
            project_name="Test",
            package_name="test",
            language="en"
        )
```

#### Integration Tests

```python
# tests/test_templates/test_hello.py
import tempfile
from pathlib import Path

from easy_tgbot.core.generator import create_project
from easy_tgbot.core.models import ProjectRequest

def test_hello_template_generation():
    with tempfile.TemporaryDirectory() as temp_dir:
        request = ProjectRequest(
            template="hello",
            destination=Path(temp_dir),
            project_name="Hello Bot",
            package_name="hello_bot",
            language="en"
        )
        
        result = create_project(**request.model_dump())
        assert result.ok
        assert (Path(temp_dir) / "src" / "hello_bot" / "bot.py").exists()
```

#### CLI Tests

```python
# tests/test_cli.py
from typer.testing import CliRunner

from easy_tgbot.cli import build_app

def test_cli_help():
    runner = CliRunner()
    app = build_app("en")
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Create production-ready Telegram bots" in result.output
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src/easy_tgbot --cov-report=html

# Run specific test categories
uv run pytest tests/test_cli.py
uv run pytest tests/test_core/

# Run with verbose output
uv run pytest -v

# Run tests matching a pattern
uv run pytest -k "test_hello"
```

### Test Data

Use `tests/data/` for test fixtures:

```
tests/data/
├── templates/
│   └── test-template/
│       ├── template.toml
│       └── project/
│           └── file.jinja
└── expected/
    └── output.json
```

## Submitting Changes

### 1. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b bugfix/issue-number
```

### 2. Make Your Changes

- Follow the code style guidelines
- Write tests for new features
- Update documentation as needed
- Ensure all tests pass

### 3. Commit Your Changes

```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "feat: add new template option

- Add option to enable/disable feature
- Update documentation
- Add tests for new functionality"
```

### 4. Push and Create Pull Request

```bash
# Push your branch
git push origin feature/your-feature-name

# Create pull request on GitHub
```

### Pull Request Template

When creating a pull request, include:

- **Description**: What does this PR do?
- **Changes**: List of changes made
- **Testing**: How was this change tested?
- **Related Issues**: Closes #XXX
- **Screenshots** (if applicable)

## Reporting Issues

### Bug Reports

Use the [bug report template](https://github.com/EarlOfCornwall/easy-tgbot-py/issues/new?assignees=&labels=bug&template=bug_report.yml) and include:

1. **Environment**: OS, Python version, uv version
2. **Steps to reproduce**: Clear, step-by-step instructions
3. **Expected behavior**: What should happen
4. **Actual behavior**: What actually happened
5. **Error messages**: Full error traceback
6. **Minimal reproduction**: Simple code that demonstrates the issue

### Issue Checklist

- [ ] I have searched existing issues to see if this bug has already been reported
- [ ] I have read the documentation and troubleshooting guide
- [ ] I have provided all the requested information above
- [ ] I can reproduce the issue consistently

## Feature Requests

Use the [feature request template](https://github.com/EarlOfCornwall/easy-tgbot-py/issues/new?assignees=&labels=enhancement&template=feature_request.yml) and include:

1. **Problem**: What problem does this feature solve?
2. **Proposed solution**: Describe the feature you'd like
3. **Use cases**: Specific scenarios where this would be helpful
4. **Alternatives**: Any alternative solutions you've considered
5. **Priority**: How important is this feature to you?

## Development Guidelines

### Core Development

#### Adding New Templates

1. Create template in `src/easy_tgbot/templates/`
2. Update `template.toml` with metadata
3. Create all necessary template files
4. Add comprehensive tests
5. Update documentation

#### Adding CLI Commands

1. Add command to `src/easy_tgbot/cli.py`
2. Add help text and options
3. Implement validation
4. Add tests in `tests/test_cli.py`
5. Update documentation

#### Adding TUI Screens

1. Create screen class in `src/easy_tgbot/tui/app.py`
2. Add CSS styling in `app.tcss`
3. Implement navigation logic
4. Add tests in `tests/test_tui.py`

### Template Development

#### Template Requirements

- Must include comprehensive tests
- Must follow project structure conventions
- Must support both EN and RU languages
- Must include proper documentation
- Must work with all supported Python versions

#### Template Testing

- Test template generation with `--dry-run`
- Test generated project functionality
- Test template options and validation
- Test internationalization

### Documentation

#### Documentation Types

1. **User Documentation**: For end users
2. **Developer Documentation**: For contributors
3. **Template Documentation**: For template developers

#### Documentation Updates

- Update README.md for new features
- Update API documentation for new functions
- Update template documentation for new templates
- Update contribution guidelines for new processes

### Release Process

1. Update version in `pyproject.toml`
2. Update CHANGELOG.md
3. Run full test suite
4. Create release tag
5. Publish to GitHub and PyPI

## Community Guidelines

### Code of Conduct

We are committed to providing a welcoming and inclusive environment. Please:

- Be respectful and constructive
- Focus on technical discussions
- Welcome newcomers and help them learn
- Be patient and kind

### Communication Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: General questions and discussions
- **Pull Requests**: Code contributions and reviews

### Getting Help

- Check the documentation first
- Search existing issues
- Create a new issue with detailed information
- Join discussions on GitHub

## Recognition

Contributors will be recognized in:

- The `CONTRIBUTORS.md` file (maintained manually)
- GitHub commit history
- Release notes for significant contributions

Thank you for contributing to easy-tgbot! 🎉