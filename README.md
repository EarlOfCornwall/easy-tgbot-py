# easy-tgbot

[![PyPI](https://img.shields.io/pypi/v/easy-tgbot)](https://pypi.org/project/easy-tgbot/)
[![Python](https://img.shields.io/pypi/pyversions/easy-tgbot)](https://pypi.org/project/easy-tgbot/)
[![License](https://img.shields.io/github/license/EarlOfCornwall/easy-tgbot-py)](https://github.com/EarlOfCornwall/easy-tgbot-py/blob/main/LICENSE)
[![CI](https://github.com/EarlOfCornwall/easy-tgbot-py/workflows/CI/badge.svg)](https://github.com/EarlOfCornwall/easy-tgbot-py/actions/workflows/ci.yml)

Create production-ready Telegram bots in seconds with easy-tgbot - a powerful Python package that generates scalable bot projects using aiogram 3.

## Features

- 🚀 **Fast Setup**: Create complete bot projects in seconds
- 🎨 **Two Interfaces**: Choose between CLI and interactive TUI
- 🌍 **Bilingual**: Full English and Russian support
- 📦 **4 Templates**: Starter, Assistant, Production, and Mini App templates
- 🔧 **Customizable**: Extensible template system with options
- 🛡️ **Safe**: Input validation and secure template rendering
- 📝 **Complete**: Generated projects include tests, CI/CD, and documentation

## Installation

### From PyPI (recommended)

```bash
pip install easy-tgbot
```

### From source

```bash
git clone https://github.com/EarlOfCornwall/easy-tgbot-py.git
cd easy-tgbot-py
uv sync
uv run pip install -e .
```

## Quick Start

### Using the CLI

```bash
# Create a new bot with the hello template
easy-tgbot new my-bot -t hello

# Navigate to your new project
cd my-bot

# Set your bot token
echo "BOT_TOKEN=your_token_here" > .env

# Install dependencies
uv sync --locked

# Run your bot
uv run my_bot
```

### Using the TUI

```bash
# Launch the interactive terminal interface
easy-tgbot tui
```

## Templates

### Hello (Starter)

A simple bot with basic commands and inline buttons.

- Features: `/start`, `/help`, inline keyboard
- Difficulty: Beginner
- Runtime: Local

### Assistant (Intermediate)

A bot with FSM (Finite State Machine), commands, and advanced interactions.

- Features: FSM states, command handlers, inline keyboard
- Difficulty: Intermediate
- Runtime: Local

### Production (Advanced)

A production-ready bot with PostgreSQL, Redis, background workers, and Docker.

- Features: Database, background tasks, Docker deployment
- Difficulty: Advanced
- Runtime: Docker

### Mini App (Advanced)

A bot with Telegram Mini App for note management.

- Features: Mini App frontend, FastAPI backend, JWT auth
- Difficulty: Advanced
- Runtime: Docker

## CLI Commands

### Create a New Project

```bash
easy-tgbot new <destination> [OPTIONS]
```

Options:

- `-t, --template`: Template to use (hello, assistant, production, miniapp)
- `-n, --name`: Project name
- `--package`: Python package name
- `-l, --language`: Project language (en, ru)
- `--git/--no-git`: Initialize Git repository (default: true)
- `--install/--no-install`: Install dependencies with `uv sync` (default: false)
- `--dry-run`: Show what would be done without writing files
- `-o`: Set template option (key=value)
- `--json`: Output results in JSON format

### Manage Templates

```bash
# List available templates
easy-tgbot templates list

# Show template details
easy-tgbot templates show <template-id>
```

### System Check

```bash
# Check your environment
easy-tgbot doctor

# Check and output in JSON format
easy-tgbot doctor --json
```

### Launch TUI

```bash
easy-tgbot tui
```

## Template Options

Templates can define custom options to customize generated projects:

```bash
# Example with production template
easy-tgbot new my-bot -t production \
  --database postgresql \
  --redis true \
  --workers 4
```

## Generated Projects

All generated projects include:

- **Project Structure**: Organized with src/, tests/, docs/
- **Dependencies**: Managed with uv and locked with uv.lock
- **Testing**: pytest suite with fixtures
- **CI/CD**: GitHub Actions workflows
- **Documentation**: README with setup instructions
- **Internationalization**: Fluent-based i18n with EN/RU support
- **Configuration**: Environment-based settings
- **Code Quality**: ruff and ty configuration

## Development

### Setting up the development environment

```bash
# Clone the repository
git clone https://github.com/EarlOfCornwall/easy-tgbot-py.git
cd easy-tgbot-py

# Install development dependencies
uv sync

# Run tests
uv run pytest

# Run the CLI
uv run easy-tgbot --help
```

### Running tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src/easy_tgbot

# Run specific test categories
uv run pytest tests/test_cli.py
uv run pytest tests/test_tui.py
```

### Code quality

```bash
# Linting
uv run ruff check src/easy_tgbot

# Formatting
uv run ruff format src/easy_tgbot

# Type checking
uv run ty check src/easy_tgbot
```

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Creating a New Template

1. Create a new template directory in `src/easy_tgbot/templates/`
2. Add a `template.toml` manifest file
3. Create a `project/` directory with your template files
4. Use `.jinja` extensions for Jinja2 templates
5. Test your template with `easy-tgbot new test-dir -t your-template`

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

- 📖 [Documentation](https://earl.of.cornwall.github.io/easy-tgbot-py/)
- 🐛 [Issues](https://github.com/EarlOfCornwall/easy-tgbot-py/issues)
- 💬 [Discussions](https://github.com/EarlOfCornwall/easy-tgbot-py/discussions)

## Other Languages

- 📖 [README на русском](README.ru.md)

## Acknowledgments

- Built with [aiogram](https://github.com/aiogram/aiogram) - the modern and asynchronous Telegram framework for Python
- Powered by [Textual](https://github.com/Textualize/textual) - for beautiful terminal user interfaces
- CLI built with [Typer](https://github.com/tiangolo/typer) - great for building CLIs
- Package management with [uv](https://github.com/astral-sh/uv) - extremely fast Python package and project manager

