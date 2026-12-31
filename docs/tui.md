# TUI Guide

The easy-tgbot Terminal User Interface (TUI) provides an interactive, visual way to create and manage Telegram bot projects. This guide will walk you through using the TUI effectively.

## Overview

The TUI is built with [Textual](https://github.com/Textualize/textual) and provides a rich, terminal-based interface with:

- 🎨 **Visual Interface**: Navigate with keyboard or mouse
- 🌍 **Bilingual Support**: Full English and Russian localization
- 📊 **Real-time Feedback**: See progress as your project is generated
- 🔧 **Interactive Configuration**: Set options before generation
- 📝 **Detailed Results**: Clear output with next steps

## Starting the TUI

```bash
easy-tgbot tui
```

*Note: The TUI requires a terminal (TTY) to run. It won't work in non-interactive environments like CI/CD or redirected output.*

## Navigation

### Keyboard Controls

| Key | Action |
|-----|--------|
| `↑/↓` | Navigate options |
| `←/→` | Switch between tabs/sections |
| `Enter` | Select/Confirm |
| `Esc` | Go back/Cancel |
| `Ctrl+Q` | Quit |
| `Ctrl+H` | Go to home |

### Mouse Controls

- **Click**: Select buttons and options
- **Scroll**: Navigate through lists
- **Double-click**: Select items (where applicable)

## TUI Screens

### 1. Home Screen

The main entry point with quick actions and system information.

**Features**:
- Project creation button
- Template browsing
- System check
- Language selection
- Environment status indicators

**Actions**:
- **Create New Bot**: Start project creation
- **View Templates**: Browse available templates
- **System Check**: Verify your environment
- **Language Toggle**: Switch between EN/RU

### 2. Templates Screen

Browse and select from available bot templates.

**Features**:
- Template list with descriptions
- Difficulty indicators
- Runtime requirements
- Quick preview

**Columns**:
- **ID**: Template identifier
- **Name**: Human-readable name
- **Level**: Difficulty (Starter/Intermediate/Advanced)
- **Runtime**: Local/Docker requirements
- **Description**: Template overview

### 3. Configuration Screen

Configure your bot project details.

**Fields**:
- **Project Name**: Human-readable name
- **Package Name**: Python import name (snake_case)
- **Destination**: Output directory
- **Git Options**: Initialize repository
- **Install Options**: Install dependencies

**Validation**:
- Real-time validation as you type
- Error highlighting for invalid inputs
- Auto-generated package name from project name

### 4. Generation Screen

Watch your project being generated in real-time.

**Features**:
- Progress indicators
- Live status updates
- Error handling
- Cancel option

**Stages**:
1. **Validation**: Checking input and environment
2. **Rendering**: Processing templates
3. **Writing**: Creating files
4. **Git**: Initializing repository (if enabled)
5. **Install**: Installing dependencies (if enabled)

### 5. Result Screen

View the generation results and next steps.

**Information**:
- Generation status (success/warnings)
- Project location
- Template used
- Next steps to run your bot

**Actions**:
- **Create Another**: Start a new project
- **Exit**: Return to terminal

### 6. Doctor Screen

Check your system environment for compatibility.

**Checks Performed**:
- Python version (3.12+ required)
- uv installation
- Git availability
- Docker (for production/miniapp templates)
- System resources

**Output**:
- Status indicators (✅/❌/⚠️)
- Fix suggestions for issues
- Performance metrics

## Tips for Using the TUI

### Best Practices

1. **Use Tab Completion**: The TUI supports tab completion for paths
2. **Read the Hints**: Footer shows available actions
3. **Use Dry Run**: Test configurations before actual generation
4. **Check System**: Run doctor first to ensure compatibility

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+Q` | Quit immediately |
| `Ctrl+H` | Return to home screen |
| `Tab` | Navigate to next field |
| `Shift+Tab` | Navigate to previous field |
| `F1` | Show help (if available) |

### Common Workflows

#### Quick Bot Creation

1. Start TUI: `easy-tgbot tui`
2. Click "Create New Bot"
3. Select "Hello" template
4. Enter project name
5. Enable Git initialization
6. Click "Generate"
7. Follow next steps from result screen

#### Advanced Bot Creation

1. Start TUI: `easy-tgbot tui`
2. Click "View Templates"
3. Select "Production" template
4. Configure options:
   - Database: PostgreSQL
   - Redis: Enabled
   - Workers: 4
5. Set project details
6. Enable Git and install dependencies
7. Click "Generate"
8. Wait for completion
9. Follow deployment instructions

#### System Check

1. Start TUI: `easy-tgbot tui`
2. Click "System Check"
3. Review results
4. Fix any issues
5. Retry project creation

## Troubleshooting

### Common Issues

#### TUI Won't Start

```bash
# Ensure you're in a terminal
echo $TERM  # Should return something like "xterm-256color"

# Try starting with explicit terminal
easy-tgbot tui
```

#### Keyboard Navigation Issues

```bash
# Try using mouse instead
# Or check terminal compatibility
export TERM=xterm-256color
easy-tgbot tui
```

#### Generation Fails

1. Check the error message in the TUI
2. Try running `easy-tgbot doctor` to check environment
3. Use `--dry-run` option to test without creating files
4. Check permissions for destination directory

### Performance Tips

- **Large Projects**: Production/miniapp templates take longer
- **Slow Networks**: Dependency installation may take time
- **Limited Resources**: Close other applications during generation

### Getting Help

If you encounter issues:

1. Check the [CLI Reference](cli.md) for command-line alternatives
2. Run `easy-tgbot doctor` to check your environment
3. See [Troubleshooting Guide](troubleshooting.md)
4. Create an issue on [GitHub](https://github.com/EarlOfCornwall/easy-tgbot-py/issues)

## Advanced Features

### Custom Themes

The TUI supports custom themes. You can customize colors by creating a `~/.config/easy-tgbot/tui.toml` file:

```toml
[theme]
primary = "#007acc"
background = "#1e1e1e"
surface = "#2d2d2d"
text = "#ffffff"
error = "#ff4444"
```

### Configuration Files

For repeated use, you can create configuration files:

```bash
# Create a config file
cat > ~/.config/easy-tgbot/config.toml << EOF
[default]
template = "hello"
language = "en"
git = true
install = false
EOF
```

### Environment Variables

Set default behavior with environment variables:

```bash
export EASY_TGBOT_LANG=ru
export EASY_TGBOT_DEFAULT_TEMPLATE=production
```

## Comparing CLI and TUI

| Feature | CLI | TUI |
|---------|-----|-----|
| Speed | Faster for simple tasks | Visual and guided |
| Complexity | Better for advanced users | Better for beginners |
| Discovery | Requires knowing commands | Interactive exploration |
| Feedback | Text-based only | Visual progress indicators |
| Batch Operations | Excellent | Not suitable |
| Remote Use | Works everywhere | Requires TTY |

Choose the interface that best fits your workflow:
- Use **CLI** for scripting, automation, and experienced users
- Use **TUI** for learning, exploration, and guided creation