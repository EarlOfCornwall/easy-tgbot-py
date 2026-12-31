# CLI Reference

The easy-tgbot command-line interface (CLI) provides a powerful way to create and manage Telegram bot projects. This reference covers all available commands and options.

## Overview

```bash
easy-tgbot [OPTIONS] COMMAND [ARGS]...
```

## Global Options

### `--lang`
Set the project language.

```bash
easy-tgbot --lang en new my-bot -t hello
easy-tgbot --lang ru new мой-бот -t hello
```

**Type**: `str`  
**Choices**: `en`, `ru`  
**Default**: System language

### `--version`
Show the version number and exit.

```bash
easy-tgbot --version
```

### `--install-completion`
Install completion for the current shell.

```bash
easy-tgbot --install-completion
```

### `--show-completion`
Show completion for the current shell, to copy it or customize the installation.

```bash
easy-tgbot --show-completion
```

### `--help`
Show this message and exit.

```bash
easy-tgbot --help
```

## Commands

### `new`

Create a new bot project.

```bash
easy-tgbot new <destination> [OPTIONS]
```

**Arguments**:
- `destination`: Directory for the new project [required]

**Options**:
- `-t, --template`: Template to use [required]
- `-n, --name`: Project name
- `--package`: Python package name
- `-l, --language`: Project language (en, ru)
- `--git/--no-git`: Initialize Git repository (default: true)
- `--install/--no-install`: Install dependencies with `uv sync` (default: false)
- `--dry-run`: Show what would be done without writing files
- `-o`: Set template option (key=value)
- `--json`: Output results in JSON format

#### Examples

```bash
# Basic usage
easy-tgbot new my-bot -t hello

# With custom name and package
easy-tgbot new my-bot -t hello -n "My Awesome Bot" --package my_awesome_bot

# With Russian language
easy-tgbot new мой-бот -t hello -l ru

# Dry run to see what would be created
easy-tgbot new my-bot -t hello --dry-run

# With template options
easy-tgbot new my-bot -t production -o database=postgresql -o redis=true

# JSON output
easy-tgbot new my-bot -t hello --json
```

### `templates`

Manage templates.

```bash
easy-tgbot templates [OPTIONS] COMMAND [ARGS]...
```

#### Subcommands

##### `list`

List available templates.

```bash
easy-tgbot templates list
```

**Options**:
- `--json`: Output in JSON format

##### `show`

Show details of one template.

```bash
easy-tgbot templates show <template-id> [OPTIONS]
```

**Arguments**:
- `template-id`: Template ID to show [required]

**Options**:
- `--json`: Output in JSON format

#### Examples

```bash
# List all templates
easy-tgbot templates list

# List templates in JSON format
easy-tgbot templates list --json

# Show template details
easy-tgbot templates show hello

# Show template details in JSON format
easy-tgbot templates show hello --json
```

### `doctor`

Check the local environment.

```bash
easy-tgbot doctor [OPTIONS]
```

**Options**:
- `--json`: Output in JSON format

#### Examples

```bash
# Run doctor check
easy-tgbot doctor

# Output in JSON format
easy-tgbot doctor --json
```

### `tui`

Launch the interactive terminal UI.

```bash
easy-tgbot tui
```

*Note: This requires a terminal (TTY) to run.*

## Template Options

Different templates support different options. Here are the available options for each template:

### Hello Template

No specific options available.

### Assistant Template

No specific options available.

### Production Template

- `database`: Database type (`postgresql`, `sqlite`)
- `redis`: Enable Redis (`true`, `false`)
- `workers`: Number of background workers (1-8)

### Mini App Template

- `auth`: Authentication method (`jwt`, `session`)
- `database`: Database type (`postgresql`, `sqlite`)

#### Examples

```bash
# Production template with PostgreSQL and Redis
easy-tgbot new my-bot -t production \
  --database postgresql \
  --redis true \
  --workers 4

# Mini App with JWT authentication
easy-tgbot new my-bot -t miniapp \
  --auth jwt \
  --database postgresql
```

## Exit Codes

easy-tgbot uses the following exit codes:

- `0`: Success
- `1`: General error
- `2`: Invalid input or validation error

## Error Handling

easy-tgbot provides clear error messages to help you troubleshoot issues:

```bash
# Example error output
x Error: Template 'unknown' not found
Available templates: hello, assistant, production, miniapp

# Use --dry-run to test without creating files
easy-tgbot new my-bot -t unknown --dry-run
```

## Shell Completion

easy-tgbot supports shell completion for bash, zsh, fish, and PowerShell:

```bash
# Install completion
easy-tgbot install-completion

# Show completion (to customize)
easy-tgbot show-completion --shell bash
```

## Configuration Files

easy-tgbot doesn't use configuration files, but you can set the default language using the `EASY_TGBOT_LANG` environment variable:

```bash
export EASY_TGBOT_LANG=ru
easy-tgbot new my-bot -t hello
```

## Examples

### Creating Different Types of Bots

```bash
# Simple bot
easy-tgbot new simple-bot -t hello

# Bot with FSM
easy-tgbot new fsm-bot -t assistant

# Production bot with PostgreSQL
easy-tgbot new prod-bot -t production \
  --database postgresql \
  --redis true

# Mini App bot
easy-tgbot new miniapp-bot -t miniapp \
  --auth jwt
```

### Working with Existing Projects

```bash
# Test without creating files
easy-tgbot new test-bot -t hello --dry-run

# See what files would be created
easy-tgbot new test-bot -t hello --dry-run | grep "Files to create"

# Check your environment
easy-tgbot doctor

# Explore templates
easy-tgbot templates list
easy-tgbot templates show production
```

## Troubleshooting

### Common CLI Issues

#### Template Not Found

```bash
# Check available templates
easy-tgbot templates list

# Verify template name
easy-tgbot templates show hello
```

#### Permission Denied

```bash
# Check destination directory permissions
ls -la /path/to/destination

# Use a different destination
easy-tgbot new ~/my-bot -t hello
```

#### Python Version Issues

```bash
# Check Python version
python --version

# easy-tgbot requires Python 3.12+
```

For more detailed troubleshooting, see the [Installation Guide](installation.md).