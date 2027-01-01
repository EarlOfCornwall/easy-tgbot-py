# Project Structure and How It Works

## Overview

easy-tgbot is a Python package that creates production-ready Telegram bots in seconds. It provides both a command-line interface (CLI) and a terminal user interface (TUI) for generating bot projects from templates.

## Project Structure

```
easy-tgbot-py/
├── src/easy_tgbot/           # Main package source code
│   ├── __init__.py           # Package initialization and exports
│   ├── cli.py                # Command-line interface
│   ├── tui/                  # Terminal User Interface
│   │   ├── app.py           # TUI application logic
│   │   └── app.tcss         # TUI styling
│   ├── locale.py             # Language detection and management
│   ├── i18n.py               # Internationalization translations
│   ├── core/                 # Core functionality
│   │   ├── __init__.py      # Core exports
│   │   ├── generator.py      # Project generation logic
│   │   ├── models.py         # Data models
│   │   ├── registry.py       # Template registry
│   │   ├── renderer.py      # Template rendering
│   │   ├── validation.py    # Input validation
│   │   ├── doctor.py        # Environment checking
│   │   └── errors.py        # Custom exceptions
│   └── templates/           # Bot templates
│       ├── hello/           # Simple starter template
│       ├── assistant/       # Intermediate FSM template
│       ├── production/      # Advanced production template
│       └── miniapp/         # Mini App template
├── tests/                   # Test suite
│   └── test_cli.py         # CLI tests
├── docs/                   # Documentation
├── .github/                # GitHub Actions workflows
├── pyproject.toml          # Project configuration
└── README.md               # Main documentation
```

## How It Works

### 1. Language Detection

The application automatically detects the system language:
- Default language is English (`en`)
- Russian (`ru`) is also supported
- Language can be changed with `--lang en` or `--lang ru` option
- Language precedence: explicit option → environment variable → system locale

### 2. Template System

Templates are stored in `src/easy_tgbot/templates/`:
- Each template has a `template.toml` manifest file
- Templates define metadata, options, and project structure
- Templates use Jinja2 for dynamic file generation
- Generated projects include proper structure, dependencies, and documentation

### 3. Project Generation

When you run `easy-tgbot new my-bot -t hello`:
1. The CLI parses arguments and validates input
2. The selected template is loaded from the registry
3. Template options are parsed and validated
4. Files are rendered using Jinja2 templates
5. The project is written to the destination directory
6. Dependencies are installed (if requested)
7. Git repository is initialized (if requested)

### 4. Core Components

#### CLI (`cli.py`)
- Built with Typer for rich CLI functionality
- Provides commands: `new`, `templates`, `doctor`, `tui`
- Supports both direct commands and interactive mode
- Handles language switching and internationalization

#### TUI (`tui/`)
- Built with Textual for terminal UI
- Provides interactive project creation
- Supports keyboard navigation and mouse interaction
- Shares the same core functionality as CLI

#### Core Module (`core/`)
- **generator.py**: Main project generation logic
- **models.py**: Data structures for projects and templates
- **registry.py**: Template discovery and management
- **renderer.py**: Jinja2 template rendering
- **validation.py**: Input validation and error handling
- **doctor.py**: Environment checking and validation
- **errors.py**: Custom exception classes

#### Internationalization (`i18n.py`, `locale.py`)
- Supports English and Russian languages
- Uses Fluent-style translations
- Automatically detects system language
- Can be overridden with command-line options

### 5. Generated Projects

Each generated project includes:
- Proper Python package structure
- Dependencies managed with uv
- Test suite with pytest
- CI/CD workflow with GitHub Actions
- Documentation with setup instructions
- Internationalization support
- Environment-based configuration
- Code quality tools (ruff, ty)

### 6. Templates

#### Hello (Starter)
- Simple bot with basic commands
- Features: `/start`, `/help`, inline keyboard
- Difficulty: Beginner
- Runtime: Local

#### Assistant (Intermediate)
- Bot with Finite State Machine (FSM)
- Features: States, command handlers, inline keyboard
- Difficulty: Intermediate
- Runtime: Local

#### Production (Advanced)
- Production-ready bot with database
- Features: PostgreSQL, Redis, background workers, Docker
- Difficulty: Advanced
- Runtime: Docker

#### Mini App (Advanced)
- Bot with Telegram Mini App
- Features: Mini App frontend, FastAPI backend, JWT auth
- Difficulty: Advanced
- Runtime: Docker

### 7. Usage Examples

```bash
# Create a new bot with English language
easy-tgbot --lang en new my-bot -t hello

# Create a production bot with specific options
easy-tgbot new my-bot -t production --database postgresql --redis true

# List available templates
easy-tgbot templates list

# Check environment
easy-tgbot doctor

# Launch interactive TUI
easy-tgbot tui
```

## Key Features

1. **Fast Setup**: Create complete bot projects in seconds
2. **Dual Interfaces**: Choose between CLI and interactive TUI
3. **Bilingual Support**: Full English and Russian support
4. **Multiple Templates**: 4 different templates for various needs
5. **Customizable**: Extensible template system with options
6. **Safe**: Input validation and secure template rendering
7. **Complete**: Generated projects include tests, CI/CD, and documentation

## Development

The project is developed with:
- Python 3.12+ support
- Modern packaging with uv
- Type hints throughout
- Comprehensive test suite
- Code quality with ruff and ty
- Documentation with MkDocs
- CI/CD with GitHub Actions