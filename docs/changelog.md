# Changelog

All notable changes to easy-tgbot will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial development setup
- Core project structure
- Template system foundation
- CLI interface with Typer
- TUI interface with Textual
- Four built-in templates (hello, assistant, production, miniapp)
- Comprehensive test suite
- Documentation with MkDocs
- GitHub Actions workflows
- Bilingual support (EN/RU)

## [0.1.0] - 2024-XX-XX

### Added
- **CLI Interface**
  - `new` command to create bot projects
  - `templates` command to list and show templates
  - `doctor` command to check environment
  - `tui` command to launch terminal UI
  - Support for `--lang`, `--json`, `--dry-run` options
  - Comprehensive error handling and validation

- **TUI Interface**
  - Interactive terminal user interface
  - Multiple screens: Home, Templates, Configure, Generating, Result, Doctor
  - Real-time progress updates
  - Keyboard and mouse navigation
  - Bilingual support (EN/RU)
  - Theme customization support

- **Templates**
  - **Hello Template**: Simple bot with /start, /help, and inline buttons
  - **Assistant Template**: Bot with FSM, commands, and advanced interactions
  - **Production Template**: Production bot with PostgreSQL, Redis, Docker
  - **Mini App Template**: Bot with Telegram Mini App and FastAPI backend

- **Core Features**
  - Project generation with Jinja2 templating
  - Git integration with automatic initialization and commits
  - Dependency installation with uv
  - Comprehensive validation and error handling
  - Internationalization support with Fluent
  - Environment variable management
  - Dry-run mode for testing

- **Development Tools**
  - Comprehensive test suite (12+ tests)
  - Code quality tools (ruff, ty)
  - Pre-commit hooks
  - Documentation with MkDocs
  - GitHub Actions CI/CD
  - PyPI publishing workflow

- **Documentation**
  - User guides for CLI and TUI
  - Template development guide
  - API reference
  - Contributing guidelines
  - Installation instructions
  - Troubleshooting guide

- **Project Structure**
  - Python package with proper organization
  - Type hints throughout
  - Comprehensive error handling
  - Logging and debugging support
  - Configuration management

### Technical Details
- Built with Python 3.12-3.14 support
- Uses aiogram 3.34 for Telegram bot framework
- Uses uv for fast dependency management
- Uses Textual for terminal UI
- Uses Typer for CLI
- Uses MkDocs for documentation
- Uses GitHub Actions for CI/CD
- MIT License

### Dependencies
- **Runtime**: aiogram, typer, textual, pydantic, jinja2
- **Development**: pytest, ruff, ty, mkdocs
- **Optional**: docker (for production/miniapp templates)

### Known Issues
- TUI requires terminal (TTY) environment
- Some advanced template options may require additional setup
- Windows support is limited (recommended to use WSL)

### Migration Guide
This is the initial release, no migration needed.

### Breaking Changes
This is the initial release, no breaking changes.

---

## Versioning

We follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html):

- **Major (X.0.0)**: Incompatible changes
- **Minor (X.Y.0)**: New features, backward compatible
- **Patch (X.Y.Z)**: Bug fixes, backward compatible

## Contributing

See [CONTRIBUTING.md](contributing.md) for guidelines on contributing to easy-tgbot.

## Support

- 📖 [Documentation](https://earl-of-cornwall.github.io/easy-tgbot-py/)
- 🐛 [Issues](https://github.com/EarlOfCornwall/easy-tgbot-py/issues)
- 💬 [Discussions](https://github.com/EarlOfCornwall/easy-tgbot-py/discussions)