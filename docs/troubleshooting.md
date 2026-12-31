# Troubleshooting Guide

This guide provides solutions to common issues you might encounter when using easy-tgbot.

## Installation Issues

### Python Version Error

**Error**: `easy-tgbot requires Python 3.12 or newer`

**Solution**:
```bash
# Check your Python version
python --version
# or
python3 --version

# If using Python < 3.12, upgrade or use a Python version manager
# Using pyenv:
pyenv install 3.14.0
pyenv global 3.14.0
```

### Permission Errors

**Error**: `Permission denied` when installing

**Solution**:
```bash
# Install for the current user only
pip install --user easy-tgbot

# Or use a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install easy-tgbot
```

### uv Installation Issues

**Error**: `uv command not found`

**Solution**:
```bash
# Download and install manually
curl -LsSf https://astral.sh/uv/install.sh | sh

# Add to your PATH
export PATH="$HOME/.cargo/bin:$PATH"

# Verify installation
uv --version
```

## CLI Issues

### Template Not Found

**Error**: `Template 'unknown' not found`

**Solution**:
```bash
# List available templates
easy-tgbot templates list

# Check template ID
easy-tgbot templates show hello

# Verify template name spelling
easy-tgbot new my-bot -t hello  # Correct
easy-tgbot new my-bot -t helo  # Wrong
```

### Destination Directory Issues

**Error**: `Destination already exists and is not empty`

**Solution**:
```bash
# Choose an empty directory
easy-tgbot new /path/to/empty/dir -t hello

# Or remove existing directory
rm -rf /path/to/existing/dir
easy-tgbot new /path/to/existing/dir -t hello
```

### Invalid Package Name

**Error**: `Package name 'invalid-name' is invalid`

**Solution**:
```bash
# Use snake_case for package names
easy-tgbot new my-bot -t hello --package my_bot

# Valid package names:
# my_bot
# telegram_bot
# awesome_bot

# Invalid package names:
# my-bot      (hyphens)
# myBot       (camelCase)
# 123bot     (starts with number)
```

### Git Issues

**Error**: `Git operation failed`

**Solution**:
```bash
# Check if Git is installed
git --version

# Configure Git user
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Disable Git initialization
easy-tgbot new my-bot -t hello --no-git
```

## TUI Issues

### TUI Won't Start

**Error**: `TUI requires a terminal (TTY)`

**Solution**:
```bash
# Ensure you're in a terminal
echo $TERM  # Should return something like "xterm-256color"

# Try starting with explicit terminal
easy-tgbot tui

# Use mouse instead of keyboard
```

### Keyboard Navigation Issues

**Solution**:
```bash
# Try using mouse instead
# Or check terminal compatibility
export TERM=xterm-256color
easy-tgbot tui
```

## Template Issues

### Hello Template

#### Bot Not Responding

**Solution**:
```bash
# Check bot token
echo $BOT_TOKEN

# Test bot manually
uv run my_bot

# Check logs
python -m my_bot
```

#### Inline Buttons Not Working

**Solution**:
```bash
# Check button handlers
cat src/my_bot/handlers.py

# Verify button callback data
# Should match handler registration
```

### Assistant Template

#### FSM Not Working

**Solution**:
```bash
# Check state definitions
cat src/my_bot/states.py

# Verify state handlers
cat src/my_bot/handlers.py

# Test state transitions manually
```

### Production Template

#### Database Connection Issues

**Error**: `Can't connect to PostgreSQL`

**Solution**:
```bash
# Check database configuration
cat .env

# Test database connection
docker-compose exec postgres psql -U user -d db

# Check logs
docker-compose logs bot
```

#### Redis Connection Issues

**Error**: `Redis connection failed`

**Solution**:
```bash
# Check Redis configuration
cat .env | grep REDIS

# Test Redis connection
docker-compose exec redis redis-cli ping

# Check logs
docker-compose logs bot
```

### Mini App Template

#### Mini App Not Loading

**Solution**:
```bash
# Check bot configuration
echo $BOT_TOKEN

# Verify Mini App URL in bot settings
# Check web server logs
docker-compose logs web
```

#### Authentication Issues

**Solution**:
```bash
# Check JWT configuration
cat .env | grep JWT

# Verify token generation
# Check auth.py for proper token handling
```

## Dependency Issues

### uv Sync Problems

**Error**: `Failed to resolve dependencies`

**Solution**:
```bash
# Update uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clear uv cache
uv cache clean

# Try again
uv sync --locked
```

### Missing Dependencies

**Error**: `ModuleNotFoundError`

**Solution**:
```bash
# Reinstall dependencies
uv sync --frozen

# Or reinstall package
uv sync --force-reinstall
```

## Performance Issues

### Slow Template Generation

**Solution**:
```bash
# Use SSD storage
# Close other applications
# Use --dry-run to test without generation
easy-tgbot new test-bot -t production --dry-run
```

### High Memory Usage

**Solution**:
```bash
# Close other applications
# Use smaller templates for testing
# Monitor memory usage
free -h
```

## Common Error Messages

### "InvalidProjectError(field, code, message)"

**Cause**: Input validation failed

**Solution**:
- Check the error message for specific details
- Validate input parameters
- Use `--dry-run` to test without creating files

### "TemplateLoadError"

**Cause**: Template manifest is invalid

**Solution**:
- Check template.toml syntax
- Validate template structure
- Use `easy-tgbot templates show <template>` to check metadata

### "GenerationError"

**Cause**: Template rendering failed

**Solution**:
- Check template files for syntax errors
- Verify Jinja2 template syntax
- Use `--dry-run` to see rendered templates

## Getting Help

### Check Your Environment

```bash
# Run system check
easy-tgbot doctor

# Check Python version
python --version

# Check uv installation
uv --version
```

### Debug Mode

```bash
# Enable verbose output
easy-tgbot new my-bot -t hello --verbose

# Check generated files
ls -la my-bot/
```

### Community Support

1. **Documentation**: Check the [full documentation](https://earl-of-cornwall.github.io/easy-tgbot-py/)
2. **Issues**: Search existing [GitHub issues](https://github.com/EarlOfCornwall/easy-tgbot-py/issues)
3. **Discussions**: Join [GitHub discussions](https://github.com/EarlOfCornwall/easy-tgbot-py/discussions)
4. **Create Issue**: Report new issues with detailed information

### Creating a Good Bug Report

When reporting issues, include:

1. **Environment**: OS, Python version, uv version
2. **Steps to reproduce**: Clear, step-by-step instructions
3. **Expected behavior**: What should happen
4. **Actual behavior**: What actually happened
5. **Error messages**: Full error traceback
6. **Minimal reproduction**: Simple code that demonstrates the issue

Example:
```bash
# Environment
OS: Ubuntu 22.04
Python: 3.12.0
uv: 0.1.15

# Steps to reproduce
easy-tgbot new test-bot -t production
cd test-bot
uv sync --locked

# Expected behavior
Bot should start without errors

# Actual behavior
Error: Can't connect to database

# Error message
Traceback (...
sqlalchemy.exc.OperationalError: (psycopg2.OperationalError) connection to server failed

# Minimal reproduction
easy-tgbot new test-bot -t production --database postgresql
```

## Prevention Tips

### Regular Updates

```bash
# Keep easy-tgbot updated
pip install --upgrade easy-tgbot

# Update generated projects
cd my-bot
uv sync --locked
```

### Backup Important Projects

```bash
# Copy generated projects
cp -r my-bot my-bot-backup

# Commit to Git
cd my-bot
git add .
git commit -m "Backup"
```

### Test Before Production

```bash
# Always test with --dry-run first
easy-tgbot new test-bot -t production --dry-run

# Test generated project
cd test-bot
uv run pytest
```

### Monitor Dependencies

```bash
# Check for security updates
pip list --outdated

# Update specific packages
uv add package-name@latest
```