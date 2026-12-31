# Installation Guide

This guide will help you install and set up easy-tgbot on your system.

## Requirements

- Python 3.12 or higher
- Unix-like system (Linux, macOS) or Windows
- [uv](https://github.com/astral-sh/uv) - fast Python package manager

## Installation Methods

### From PyPI (Recommended)

The easiest way to install easy-tgbot is from PyPI:

```bash
pip install easy-tgbot
```

This will install easy-tgbot and all its runtime dependencies.

### From Source

If you want to install the development version or contribute to the project:

```bash
# Clone the repository
git clone https://github.com/EarlOfCornwall/easy-tgbot-py.git
cd easy-tgbot-py

# Install dependencies
uv sync

# Install the package in development mode
uv run pip install -e .
```

### Using uv

If you prefer using uv directly:

```bash
uv add easy-tgbot
```

## Verification

After installation, you can verify that easy-tgbot is working correctly:

```bash
# Check the version
easy-tgbot --version

# Show help
easy-tgbot --help

# List available templates
easy-tgbot templates list
```

## System Requirements

### Python Version

easy-tgbot supports Python 3.12, 3.13, and 3.14. You can check your Python version with:

```bash
python --version
# or
python3 --version
```

### Operating System

easy-tgbot is designed to work on:

- **Linux**: Ubuntu 20.04+, Debian 10+, Fedora 32+, CentOS 8+
- **macOS**: 10.15 (Catalina) and later
- **Windows**: 10 and later (with WSL recommended for best experience)

### Dependencies

easy-tgbot requires the following to be installed on your system:

- **Git**: For version control and template management
- **Python**: 3.12+ with pip
- **uv**: Fast Python package manager (recommended)

#### Installing Dependencies

**On Ubuntu/Debian:**

```bash
sudo apt update
sudo apt install git python3 python3-pip
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**On macOS (using Homebrew):**

```bash
brew install git python uv
```

**On Windows (using winget):**

```bash
winget install --id Git.Git
winget install --id Python.Python.3.12
winget install --id astral.uv
```

## Configuration

### Environment Variables

easy-tgbot respects the following environment variables:

- `EASY_TGBOT_LANG`: Set the default language (en or ru)
- `UV_CACHE_DIR`: Custom uv cache directory

### Shell Completion

easy-tgbot provides shell completion for bash, zsh, fish, and PowerShell:

```bash
# Install completion for your current shell
easy-tgbot install-completion

# Show completion for a specific shell
easy-tgbot show-completion --shell bash
```

## Troubleshooting

### Common Issues

#### Python Version Error

If you see a Python version error:

```bash
# Check your Python version
python --version

# If using Python < 3.12, upgrade or use a Python version manager
# Using pyenv:
pyenv install 3.14.0
pyenv global 3.14.0
```

#### Permission Errors

If you encounter permission errors on Unix systems:

```bash
# Install for the current user only
pip install --user easy-tgbot

# Or use a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install easy-tgbot
```

#### uv Installation Issues

If uv installation fails:

```bash
# Download and install manually
curl -LsSf https://astral.sh/uv/install.sh | sh

# Add to your PATH
export PATH="$HOME/.cargo/bin:$PATH"
```

### Getting Help

If you encounter issues during installation:

1. Check the [troubleshooting guide](troubleshooting.md)
2. Search existing [issues](https://github.com/EarlOfCornwall/easy-tgbot-py/issues)
3. Create a new issue with:
   - Your operating system and version
   - Python version (`python --version`)
   - uv version (`uv --version`)
   - The full error message
   - Steps you've already tried

## Next Steps

Once easy-tgbot is installed, you can:

1. [Read the CLI Reference](cli.md)
2. [Try the TUI Guide](tui.md)
3. [Explore the Templates](templates.md)
4. [Create Your First Bot](index.md#quick-start)