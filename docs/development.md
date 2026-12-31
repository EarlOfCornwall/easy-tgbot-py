# Template Development Guide

This guide explains how to create custom templates for easy-tgbot. Templates are the foundation of easy-tgbot - they define the structure, code, and configuration of the bot projects that users generate.

## Overview

A template is a collection of files and configuration that defines a complete bot project. When a user runs `easy-tgbot new my-bot -t my-template`, easy-tgbot:

1. Loads the template manifest (`template.toml`)
2. Renders all template files using Jinja2
3. Writes the files to the destination directory
4. Runs post-generation actions (git, install)

## Template Structure

```
my-template/
├── template.toml          # Template manifest (required)
└── project/              # Template files (required)
    ├── file1.jinja       # Jinja2 template
    ├── file2.jinja
    ├── static/
    │   └── file3         # Static file (no Jinja2 processing)
    └── subdir/
        └── file4.jinja
```

### Template Manifest (`template.toml`)

The manifest defines the template metadata and options:

```toml
[template]
id = "my-template"
name = { en = "My Template", ru = "Мой Шаблон" }
tagline = { en = "A custom template", ru = "Пользовательский шаблон" }
difficulty = "intermediate"
runtime = "local"
highlights = ["feature1", "feature2"]
tags = ["custom", "example"]

[[template.options]]
key = "feature_flag"
type = "bool"
label = { en = "Enable feature", ru = "Включить функцию" }
default = true
when_key = "advanced_mode"
when_equals = true

[[template.options]]
key = "database_type"
type = "choice"
label = { en = "Database type", ru = "Тип базы данных" }
choices = ["sqlite", "postgresql"]
default = "sqlite"
```

### Template Files

Template files use Jinja2 templating with these special variables:

- `{{ package_name }}`: Python package name (snake_case)
- `{{ project_name }}`: Human-readable project name
- `{{ options.option_key }}`: Template option values
- `{% raw %}{{ variable }}{% endraw %}`: Escape Jinja2 syntax

## Creating a Template

### Step 1: Create Template Directory

```bash
mkdir -p src/easy_tgbot/templates/my-template/project
```

### Step 2: Create Manifest

Create `src/easy_tgbot/templates/my-template/template.toml`:

```toml
[template]
id = "my-template"
name = { en = "My Custom Template", ru = "Мой Пользовательский Шаблон" }
tagline = { en = "A custom template example", ru = "Пример пользовательского шаблона" }
difficulty = "intermediate"
runtime = "local"
highlights = ["custom_feature", "example_code"]
tags = ["custom", "example"]

[[template.options]]
key = "include_tests"
type = "bool"
label = { en = "Include tests", ru = "Включить тесты" }
default = true

[[template.options]]
key = "framework"
type = "choice"
label = { en = "UI Framework", ru = "UI Фреймворк" }
choices = ["none", "custom"]
default = "none"
```

### Step 3: Create Template Files

Create your template files in the `project/` directory:

#### `pyproject.toml.jinja`

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "{{ package_name }}"
version = "0.1.0"
description = "{{ project_name }}"
requires-python = ">=3.12"
dependencies = [
    "aiogram>=3.0.0",
{% if options.include_tests %}
    "pytest",
    "pytest-asyncio",
{% endif %}
]

[project.scripts]
{{ package_name }} = "{{ package_name }}.__main__:main"
```

#### `src/{{ package_name }}/bot.py.jinja`

```python
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils.keyboard import InlineKeyboardBuilder

{% if options.framework == "custom" %}
from .custom_framework import CustomFramework
{% endif %}

bot = Bot(token="BOT_TOKEN", parse_mode="HTML")
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    builder = InlineKeyboardBuilder()
    builder.add(types.InlineKeyboardButton(
        text="📚 Help",
        callback_data="help"
    ))
    
    await message.answer(
        f"Hello! I'm <b>{project_name}</b>! 🤖",
        reply_markup=builder.as_markup()
    )

{% if options.include_tests %}
async def get_test_message():
    return Message(
        chat_id=123,
        from_user=types.User(id=123, is_bot=False, first_name="Test"),
        text="test"
    )
{% endif %}

if __name__ == "__main__":
    import asyncio
    
    async def main():
        await dp.start_polling(bot)
    
    asyncio.run(main())
```

### Step 4: Create Static Files

For files that shouldn't be processed by Jinja2, place them in a `static/` directory:

```
my-template/
└── project/
    └── static/
        └── LICENSE
```

### Step 5: Test Your Template

```bash
# Test dry-run
uv run easy-tgbot new /tmp/test-my-template -t my-template --dry-run

# Generate a real project
uv run easy-tgbot new /tmp/test-my-template -t my-template

# Test the generated project
cd /tmp/test-my-template
uv sync --locked
uv run my-template
```

## Advanced Template Features

### Conditional Rendering

Use Jinja2 conditionals to include/exclude code:

```jinja
{% if options.include_tests %}
# Test code here
def test_example():
    assert True
{% endif %}
```

### Loops

Generate multiple similar files:

```jinja
{% for feature in ["auth", "notifications", "analytics"] %}
src/{{ package_name }}/{{ feature }}.py:
    def {{ feature }}_feature():
        return f"{{ feature }} is enabled"
{% endfor %}
```

### File Inclusion

Include common content from other files:

```jinja
# Include common header
{% include "common/header.jinja" %}

# Template-specific content
def custom_function():
    pass

# Include common footer
{% include "common/footer.jinja" %}
```

### Custom Filters

Create custom Jinja2 filters for common operations:

```python
# In your template's __init__.py
from jinja2 import Environment

def to_snake_case(value):
    return value.lower().replace(" ", "_")

env = Environment()
env.filters["snake_case"] = to_snake_case
```

### Post-Generation Hooks

Template can define custom actions after generation:

```jinja
# In template.toml
[template]
hooks = ["post_gen_hook"]

# In project/hooks.py.jinja
def post_gen_hook():
    # Custom post-generation logic
    print("Post-generation hook executed!")
```

## Best Practices

### 1. Keep Templates Simple

- Focus on one specific use case
- Avoid overly complex logic
- Use clear, readable templates

### 2. Follow Project Structure

- Maintain consistent file organization
- Use descriptive names
- Group related functionality together

### 3. Provide Good Defaults

- Sensible default values for options
- Clear documentation of available options
- Helpful comments in generated code

### 4. Include Comprehensive Tests

- Unit tests for core functionality
- Integration tests for bot features
- Test configuration files

### 5. Document Your Template

- Create a README.md for the template
- Include usage examples
- Document available options

### 6. Use Type Hints

- Add type hints to all generated code
- Use modern Python features
- Follow PEP 8 style guidelines

## Template Testing

### Unit Testing Templates

Create tests for your template:

```python
# tests/test_my_template.py
import tempfile
from pathlib import Path

from easy_tgbot.core.generator import create_project
from easy_tgbot.core.models import ProjectRequest

def test_my_template_generation():
    with tempfile.TemporaryDirectory() as temp_dir:
        request = ProjectRequest(
            template="my-template",
            destination=Path(temp_dir),
            project_name="Test Bot",
            package_name="test_bot",
            language="en",
            options={"include_tests": True},
            git=True,
            install=False,
            dry_run=False
        )
        
        result = create_project(**request.model_dump())
        assert result.ok
        assert (Path(temp_dir) / "src" / "test_bot" / "bot.py").exists()
```

### Integration Testing

Test the generated project:

```python
def test_generated_bot():
    with tempfile.TemporaryDirectory() as temp_dir:
        # Generate project
        request = ProjectRequest(
            template="my-template",
            destination=Path(temp_dir),
            project_name="Test Bot",
            package_name="test_bot",
            language="en",
            options={"include_tests": True},
            git=True,
            install=False,
            dry_run=False
        )
        
        result = create_project(**request.model_dump())
        assert result.ok
        
        # Test generated code
        bot_file = Path(temp_dir) / "src" / "test_bot" / "bot.py"
        content = bot_file.read_text()
        assert "def cmd_start" in content
        assert "async def main" in content
```

## Publishing Templates

### Local Templates

Place templates in `src/easy_tgbot/templates/` to use them locally.

### Shared Templates

To share templates with others:

1. Create a separate repository for your template
2. Document the template structure and options
3. Provide installation instructions

### Template Repositories

Consider creating a template marketplace or collection:

```bash
# Example: Template collection repository
easy-tgbot-templates/
├── my-template/
│   ├── template.toml
│   └── project/
├── another-template/
│   ├── template.toml
│   └── project/
└── README.md
```

## Troubleshooting

### Common Issues

#### Template Not Found

```bash
# Check template ID
ls src/easy_tgbot/templates/

# Verify template.toml syntax
tomli-cli validate src/easy_tgbot/templates/my-template/template.toml
```

#### Jinja2 Errors

```bash
# Check template syntax
uv run python -c "
from jinja2 import Environment, FileSystemLoader
env = Environment(loader=FileSystemLoader('src/easy_tgbot/templates/my-template/project'))
template = env.get_template('bot.py.jinja')
print(template.render())
"
```

#### Missing Variables

```bash
# Check available variables
echo "Available variables: {{ package_name }}, {{ project_name }}, {{ options.* }}"
```

### Debugging Templates

1. Use `--dry-run` to see what would be generated
2. Check rendered templates with verbose output
3. Validate template manifest syntax
4. Test with minimal options first

## Next Steps

- Explore the [existing templates](templates.md)
- Learn about [CLI usage](cli.md)
- Try the [TUI interface](tui.md)
- Contribute to the project [contribution guide](contributing.md)