# Templates

easy-tgbot comes with four professionally designed templates to help you create different types of Telegram bots. Each template is carefully crafted with best practices, comprehensive testing, and production-ready configurations.

## Overview

| Template | Difficulty | Runtime | Best For |
|----------|------------|---------|----------|
| Hello | Starter | Local | Simple bots, learning, quick prototypes |
| Assistant | Intermediate | Local | Bots with FSM, commands, advanced interactions |
| Production | Advanced | Docker | Production bots with databases and background tasks |
| Mini App | Advanced | Docker | Bots with web interfaces and Mini Apps |

## Hello Template

A simple yet complete bot template for getting started quickly.

### Features

- Basic bot setup with aiogram
- `/start` and `/help` commands
- Inline keyboard buttons
- Environment variable configuration
- Basic internationalization (EN/RU)
- Test suite with pytest
- GitHub Actions CI/CD

### Generated Files

```
hello-bot/
├── .env.example
├── .env
├── .github/workflows/
│   └── ci.yml
├── .gitignore
├── .python-version
├── LICENSE
├── README.md
├── pyproject.toml
├── src/hello_bot/
│   ├── __init__.py
│   ├── __main__.py
│   ├── bot.py
│   ├── config.py
│   ├── handlers.py
│   └── i18n.py
│   └── locales/
│       ├── en/
│       │   └── messages.ftl
│       └── ru/
│           └── messages.ftl
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── factories.py
│   ├── test_handlers.py
│   └── test_i18n.py
└── uv.lock
```

### Usage

```bash
easy-tgbot new my-bot -t hello
cd my-bot
echo "BOT_TOKEN=your_token_here" > .env
uv sync --locked
uv run my_bot
```

### Customization

The Hello template is designed to be easily extended:

1. **Add Commands**: Edit `src/hello_bot/handlers.py`
2. **Add Features**: Modify `src/hello_bot/bot.py`
3. **Update Texts**: Edit `src/hello_bot/locales/*/messages.ftl`
4. **Add Tests**: Extend `tests/test_handlers.py`

## Assistant Template

A more advanced template with Finite State Machine (FSM) support.

### Features

- FSM implementation for complex conversations
- Command handlers with arguments
- State management and persistence
- Inline keyboards and reply keyboards
- Advanced internationalization
- Comprehensive test coverage
- Error handling and recovery

### Generated Files

```
assistant-bot/
├── .env.example
├── .env
├── .github/workflows/
│   └── ci.yml
├── .gitignore
├── .python-version
├── LICENSE
├── README.md
├── pyproject.toml
├── src/assistant_bot/
│   ├── __init__.py
│   ├── __main__.py
│   ├── bot.py
│   ├── config.py
│   ├── handlers.py
│   ├── i18n.py
│   └── states.py
│   └── locales/
│       ├── en/
│       │   └── messages.ftl
│       └── ru/
│           └── messages.ftl
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── factories.py
│   ├── test_handlers.py
│   └── test_states.py
└── uv.lock
```

### Usage

```bash
easy-tgbot new my-assistant -t assistant
cd my-assistant
echo "BOT_TOKEN=your_token_here" > .env
uv sync --locked
uv run my_assistant
```

### FSM Example

The template includes a sample conversation flow:

1. User starts a conversation
2. Bot asks for user information
3. Bot processes the information
4. Bot provides a response

### Customization

1. **States**: Edit `src/assistant_bot/states.py`
2. **Handlers**: Update `src/assistant_bot/handlers.py`
3. **Conversation Flow**: Modify state transitions
4. **UI Elements**: Customize keyboards and messages

## Production Template

A production-ready template with database, background tasks, and Docker support.

### Features

- PostgreSQL database with SQLAlchemy 2
- Redis for caching and background tasks
- Background workers with arq
- Scheduled tasks with APScheduler
- Docker Compose for deployment
- Environment-based configuration
- Comprehensive logging
- Health checks
- Production-ready settings

### Generated Files

```
production-bot/
├── .env.example
├── .env
├── .github/workflows/
│   ├── ci.yml
│   └── deploy.yml
├── .gitignore
├── .python-version
├── LICENSE
├── README.md
├── docker-compose.yml
├── pyproject.toml
├── src/production_bot/
│   ├── __init__.py
│   ├── __main__.py
│   ├── api.py
│   ├── bot.py
│   ├── config.py
│   ├── database.py
│   ├── handlers.py
│   ├── i18n.py
│   ├── models.py
│   ├── scheduler.py
│   ├── utils.py
│   └── worker.py
│   └── locales/
│       ├── en/
│       │   └── messages.ftl
│       └── ru/
│           └── messages.ftl
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── factories.py
│   ├── test_api.py
│   ├── test_handlers.py
│   └── test_worker.py
└── uv.lock
```

### Usage

```bash
easy-tgbot new my-prod-bot -t production \
  --database postgresql \
  --redis true \
  --workers 4
cd my-prod-bot
echo "BOT_TOKEN=your_token_here" > .env
echo "DATABASE_URL=postgresql://user:pass@localhost/db" >> .env
docker-compose up -d
uv sync --locked
uv run production_bot
```

### Architecture

The template follows a clean architecture:

1. **Bot Layer**: Telegram bot interactions
2. **API Layer**: FastAPI for webhooks and internal APIs
3. **Database Layer**: SQLAlchemy models and operations
4. **Worker Layer**: Background task processing
5. **Scheduler Layer**: Periodic task execution

### Customization

1. **Models**: Edit `src/production_bot/models.py`
2. **Handlers**: Update `src/production_bot/handlers.py`
3. **APIs**: Modify `src/production_bot/api.py`
4. **Workers**: Customize `src/production_bot/worker.py`
5. **Scheduling**: Update `src/production_bot/scheduler.py`
6. **Configuration**: Adjust `src/production_bot/config.py`

## Mini App Template

A modern template with Telegram Mini App for web-like interactions.

### Features

- Telegram Mini App frontend
- FastAPI backend
- JWT authentication
- PostgreSQL database
- initData validation
- Responsive web interface
- Secure session management
- RESTful API design

### Generated Files

```
miniapp-bot/
├── .env.example
├── .env
├── .github/workflows/
│   ├── ci.yml
│   └── deploy.yml
├── .gitignore
├── .python-version
├── LICENSE
├── README.md
├── docker-compose.yml
├── pyproject.toml
├── src/miniapp_bot/
│   ├── __init__.py
│   ├── __main__.py
│   ├── auth.py
│   ├── bot.py
│   ├── config.py
│   ├── database.py
│   ├── handlers.py
│   ├── i18n.py
│   ├── models.py
│   └── utils.py
│   └── web/
│       ├── index.html
│       ├── manifest.json
│       ├── script.js
│       └── style.css
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_handlers.py
│   └── test_web.py
└── uv.lock
```

### Usage

```bash
easy-tgbot new my-miniapp -t miniapp \
  --auth jwt \
  --database postgresql
cd my-miniapp
echo "BOT_TOKEN=your_token_here" > .env
echo "DATABASE_URL=postgresql://user:pass@localhost/db" >> .env
docker-compose up -d
uv sync --locked
uv run miniapp_bot
```

### Mini App Features

The generated Mini App includes:

1. **Note Management**: Create, read, update, delete notes
2. **User Authentication**: JWT-based auth with Telegram initData
3. **Responsive Design**: Works on all device sizes
4. **Real-time Updates**: WebSocket-like updates using polling
5. **Local Storage**: Browser-based data persistence

### Customization

1. **Frontend**: Modify `web/` files
2. **API**: Update `src/miniapp_bot/api.py` (if present)
3. **Authentication**: Customize `src/miniapp_bot/auth.py`
4. **Models**: Edit `src/miniapp_bot/models.py`
5. **Handlers**: Update `src/miniapp_bot/handlers.py`

## Template Options

Each template supports specific options for customization:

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

## Template Development

If you want to create your own templates, see the [Template Development Guide](development.md).

## Best Practices

### Choosing a Template

1. **Start with Hello**: For learning and simple bots
2. **Use Assistant**: For bots with complex conversations
3. **Choose Production**: For production systems with databases
4. **Pick Mini App**: For bots needing web interfaces

### Template Customization

1. **Understand the Code**: Read through all generated files
2. **Run Tests**: Ensure all tests pass before modifying
3. **Follow Patterns**: Maintain the existing code structure
4. **Update Documentation**: Keep README and comments current

### Migration Between Templates

You can't directly migrate between templates, but you can:

1. **Copy Code**: Move relevant code from one template to another
2. **Reuse Components**: Share handlers, models, and utilities
3. **Combine Features**: Merge features from multiple templates

## Troubleshooting

### Common Template Issues

#### Database Connection Errors (Production/Mini App)

```bash
# Check database configuration
cat .env

# Test database connection
docker-compose exec postgres psql -U user -d db

# Check logs
docker-compose logs bot
```

#### Mini App Not Loading

```bash
# Check bot configuration
echo $BOT_TOKEN

# Verify Mini App URL in bot settings
# Check web server logs
docker-compose logs web
```

#### Worker Not Starting (Production)

```bash
# Check worker configuration
cat .env | grep WORKER

# Check worker logs
docker-compose logs worker

# Test worker manually
uv run python -m src.production_bot.worker
```

### Getting Help

1. Check the [CLI Reference](cli.md) for command-line options
2. Run `easy-tgbot doctor` to check your environment
3. See [Troubleshooting Guide](troubleshooting.md)
4. Create an issue on [GitHub](https://github.com/EarlOfCornwall/easy-tgbot-py/issues)

## Next Steps

- Learn about [CLI usage](cli.md)
- Explore the [TUI interface](tui.md)
- Create your own [custom templates](development.md)
- Contribute to the project [contribution guide](contributing.md)