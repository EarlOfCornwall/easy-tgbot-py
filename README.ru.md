# easy-tgbot

[![PyPI](https://img.shields.io/pypi/v/easy-tgbot)](https://pypi.org/project/easy-tgbot/)
[![Python](https://img.shields.io/pypi/pyversions/easy-tgbot)](https://pypi.org/project/easy-tgbot/)
[![License](https://img.shields.io/github/license/EarlOfCornwall/easy-tgbot-py)](https://github.com/EarlOfCornwall/easy-tgbot-py/blob/main/LICENSE)
[![CI](https://github.com/EarlOfCornwall/easy-tgbot-py/workflows/CI/badge.svg)](https://github.com/EarlOfCornwall/easy-tgbot-py/actions/workflows/ci.yml)

Создавайте готовые к продакшену Telegram-боты за секунды с помощью easy-tgbot - мощного Python-пакета, который генерирует масштабируемые проекты ботов с использованием aiogram 3.

## Особенности

- 🚀 **Быстрый старт**: Создавайте полные проекты ботов за секунды
- 🎨 **Два интерфейса**: Выбирайте между CLI и интерактивным TUI
- 🌍 **Двуязычность**: Полная поддержка английского и русского языков
- 📦 **4 шаблона**: Стартовый, Ассистент, Продакшен и Mini App шаблоны
- 🔧 **Настраиваемые**: Расширяемая система шаблонов с опциями
- 🛡️ **Безопасно**: Валидация ввода и безопасный рендеринг шаблонов
- 📝 **Полный комплект**: Сгенерированные проекты включают тесты, CI/CD и документацию

## Установка

### Из PyPI (рекомендуется)

```bash
pip install easy-tgbot
```

### Из исходного кода

```bash
git clone https://github.com/EarlOfCornwall/easy-tgbot-py.git
cd easy-tgbot-py
uv sync
uv run pip install -e .
```

## Быстрый старт

### Использование CLI

```bash
# Создать нового бота с шаблоном hello
easy-tgbot new my-bot -t hello

# Перейти в новый проект
cd my-bot

# Установить токен бота
echo "BOT_TOKEN=ваш_токен_здесь" > .env

# Установить зависимости
uv sync --locked

# Запустить бота
uv run my_bot
```

### Использование TUI

```bash
# Запустить интерактивный терминальный интерфейс
easy-tgbot tui
```

## Шаблоны

### Hello (Стартовый)

Простой бот с базовыми командами и inline-кнопками.

- Функции: `/start`, `/help`, inline-клавиатура
- Сложность: Начальный
- Среда: Локальная

### Assistant (Средний)

Бот с FSM (конечным автоматом), командами и продвинутыми взаимодействиями.

- Функции: Состояния FSM, обработчики команд, inline-клавиатура
- Сложность: Средний
- Среда: Локальная

### Production (Продвинутый)

Готовый к продакшену бот с PostgreSQL, Redis, фоновыми задачами и Docker.

- Функции: База данных, фоновые задачи, Docker-развертывание
- Сложность: Продвинутый
- Среда: Docker

### Mini App (Продвинутый)

Бот с Telegram Mini App для управления заметками.

- Функции: Mini App frontend, FastAPI backend, JWT аутентификация
- Сложность: Продвинутый
- Среда: Docker

## Команды CLI

### Создание нового проекта

```bash
easy-tgbot new <destination> [OPTIONS]
```

Опции:

- `-t, --template`: Используемый шаблон (hello, assistant, production, miniapp)
- `-n, --name`: Название проекта
- `--package`: Имя Python-пакета
- `-l, --language`: Язык проекта (en, ru)
- `--git/--no-git`: Инициализировать Git-репозиторий (по умолчанию: true)
- `--install/--no-install`: Установить зависимости с `uv sync` (по умолчанию: false)
- `--dry-run`: Показать, что будет сделано, без записи файлов
- `-o`: Установить опцию шаблона (ключ=значение)
- `--json`: Вывести результаты в формате JSON

### Управление шаблонами

```bash
# Список доступных шаблонов
easy-tgbot templates list

# Показать детали шаблона
easy-tgbot templates show <template-id>
```

### Проверка системы

```bash
# Проверить окружение
easy-tgbot doctor

# Проверить и вывести в формате JSON
easy-tgbot doctor --json
```

### Запуск TUI

```bash
easy-tgbot tui
```

## Опции шаблонов

Шаблоны могут определять пользовательские опции для настройки генерируемых проектов:

```bash
# Пример с шаблоном production
easy-tgbot new my-bot -t production \
  --database postgresql \
  --redis true \
  --workers 4
```

## Сгенерированные проекты

Все сгенерированные проекты включают:

- **Структура проекта**: Организована с src/, tests/, docs/
- **Зависимости**: Управляются с помощью uv и фиксируются uv.lock
- **Тестирование**: Набор pytest с фикстурами
- **CI/CD**: GitHub Actions workflows
- **Документация**: README с инструкциями по установке
- **Интернационализация**: i18n на основе Fluent с поддержкой EN/RU
- **Конфигурация**: Настройки на основе переменных окружения
- **Качество кода**: Конфигурация ruff и ty
- **Лицензия**: MIT

## Разработка

### Настройка окружения разработки

```bash
# Клонировать репозиторий
git clone https://github.com/EarlOfCornwall/easy-tgbot-py.git
cd easy-tgbot-py

# Установить зависимости разработки
uv sync

# Запустить тесты
uv run pytest

# Запустить CLI
uv run easy-tgbot --help
```

### Запуск тестов

```bash
# Запустить все тесты
uv run pytest

# Запустить с покрытием
uv run pytest --cov=src/easy_tgbot

# Запустить конкретные категории тестов
uv run pytest tests/test_cli.py
uv run pytest tests/test_tui.py
```

### Качество кода

```bash
# Линтинг
uv run ruff check src/easy_tgbot

# Форматирование
uv run ruff format src/easy_tgbot

# Проверка типов
uv run ty check src/easy_tgbot
```

## Вклад

Мы приветствуем вклад! Пожалуйста, ознакомьтесь с [CONTRIBUTING.md](CONTRIBUTING.md) для инструкций.

### Создание нового шаблона

1. Создайте новый каталог шаблона в `src/easy_tgbot/templates/`
2. Добавьте файл манифеста `template.toml`
3. Создайте каталог `project/` с файлами вашего шаблона
4. Используйте расширения `.jinja` для шаблонов Jinja2
5. Протестируйте ваш шаблон с помощью `easy-tgbot new test-dir -t your-template`

## Лицензия

Этот проект распространяется под лицензией MIT - см. файл [LICENSE](LICENSE) для деталей.

## Поддержка

- 📖 [Документация](https://earlofcornwall.github.io/easy-tgbot-py/)
- 🐛 [Issues](https://github.com/EarlOfCornwall/easy-tgbot-py/issues)
- 💬 [Обсуждения](https://github.com/EarlOfCornwall/easy-tgbot-py/discussions)

## Благодарности

- Создан с использованием [aiogram](https://github.com/aiogram/aiogram) - современной и асинхронной Telegram-фреймворка для Python
- Работает на [Textual](https://github.com/Textualize/textual) - для создания красивых терминальных интерфейсов
- CLI построен на [Typer](https://github.com/tiangolo/typer) - отлично подходит для создания CLI
- Управление пакетами с помощью [uv](https://github.com/astral-sh/uv) - чрезвычайно быстрый менеджер Python-пакетов и проектов

