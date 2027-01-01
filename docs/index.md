# easy-tgbot

Create production-ready Telegram bots in seconds with easy-tgbot - a powerful Python package that generates scalable bot projects using aiogram 3.

## Features

- 🚀 **Fast Setup**: Create complete bot projects in seconds
- 🎨 **Two Interfaces**: Choose between CLI and interactive TUI
- 🌍 **Bilingual**: Full English and Russian support
- 📦 **4 Templates**: Starter, Assistant, Production, and Mini App templates
- 🔧 **Customizable**: Extensible template system with options
- 🛡️ **Safe**: Input validation and secure template rendering
- 📝 **Complete**: Generated projects include tests, CI/CD, and documentation

## Quick Start

### Installation

```bash
pip install easy-tgbot
```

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

### Assistant (Intermediate)
A bot with FSM (Finite State Machine), commands, and advanced interactions.

### Production (Advanced)
A production-ready bot with PostgreSQL, Redis, background workers, and Docker.

### Mini App (Advanced)
A bot with Telegram Mini App for note management.

## Documentation

- [Installation Guide](installation.md)
- [CLI Reference](cli.md)
- [TUI Guide](tui.md)
- [Templates](templates.md)
- [Template Development](development.md)
- [Contributing](contributing.md)
- [Changelog](changelog.md)

## Support

- 📖 [Documentation](https://earl-of-cornwall.github.io/easy-tgbot-py/)
- 🐛 [Issues](https://github.com/EarlOfCornwall/easy-tgbot-py/issues)
- 💬 [Discussions](https://github.com/EarlOfCornwall/easy-tgbot-py/discussions)

## License

This project is licensed under the MIT License. See the [LICENSE](../LICENSE) file for details.

---

Built with [aiogram](https://github.com/aiogram/aiogram), [Textual](https://github.com/Textualize/textual), and [Typer](https://github.com/tiangolo/typer).