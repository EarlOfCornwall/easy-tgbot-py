"""Localization support for easy-tgbot."""

from __future__ import annotations

import re
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import typer
from rich.text import Text

from easy_tgbot.core.errors import InvalidProjectError
from easy_tgbot.locale import Locale

# English translations
_EN = {
    # CLI
    "cli.error": "Error",
    "cli.creating": "Creating {name} from {template} template",
    "cli.result.ready": "Your bot is ready!",
    "cli.result.ready_warnings": "Your bot is ready (with warnings)",
    "cli.result.location": "Location",
    "cli.result.template": "Template",
    "cli.result.package": "Package",
    "cli.result.language": "Language",
    "cli.next_steps": "Next steps",
    "cli.next_step.env": "Set BOT_TOKEN in {path}",
    "cli.files.title": "Files to create",
    "cli.dry_run.title": "Dry run: no files will be written",
    "cli.doctor.title": "System Check",
    "cli.doctor.col.check": "Check",
    "cli.doctor.col.status": "Status",
    "cli.doctor.col.details": "Details",
    "cli.doctor.attention": "Please address the issues above before using easy-tgbot.",
    "cli.doctor.optional_missing": "All required checks passed. Some optional features are missing.",
    "cli.doctor.ready": "All checks passed!",
    "cli.templates.title": "Available Templates",
    "cli.templates.col.id": "ID",
    "cli.templates.col.name": "Name",
    "cli.templates.col.level": "Level",
    "cli.templates.col.runtime": "Runtime",
    "cli.templates.col.tagline": "Tagline",
    "cli.templates.hint": "Use 'easy-tgbot templates show <id>' for details",
    "cli.template.highlights": "Highlights",
    "cli.template.tags": "Tags",
    "cli.template.options": "Options",
    "cli.template.options.none": "No options",
    "cli.template.default": "default",
    "cli.template.usage": "easy-tgbot new ./my-bot -t {id} --package {example}",
    # Commands
    "cmd.root.help": "Create production-ready Telegram bots in seconds",
    "cmd.new.help": "Create a new bot project",
    "cmd.templates.help": "Manage templates",
    "cmd.templates.list.help": "List available templates",
    "cmd.templates.show.help": "Show details of one template",
    "cmd.doctor.help": "Check the local environment",
    "cmd.tui.help": "Open the interactive terminal UI",
    # Options
    "opt.lang.help": "Set the project language (en, ru)",
    "opt.json.help": "Output results in JSON format",
    "new.arg.destination.help": "Directory for the new project",
    "new.opt.template.help": "Template to use",
    "new.opt.name.help": "Project name",
    "new.opt.package.help": "Python package name",
    "new.opt.language.help": "Project language (en, ru)",
    "new.opt.git.help": "Initialize Git repository",
    "new.opt.install.help": "Install dependencies with 'uv sync'",
    "new.opt.dry_run.help": "Show what would be done without writing files",
    "new.opt.option.help": "Set template option (key=value)",
    "templates.show.arg.template.help": "Template ID to show",
    # Stages
    "stage.validate": "Validating request",
    "stage.render": "Rendering template",
    "stage.write": "Writing project files",
    "stage.git_init": "Initializing Git",
    "stage.install": "Installing dependencies",
    "stage.git_commit": "Committing to Git",
    # Events
    "event.started": "started",
    "event.succeeded": "done",
    "event.skipped": "skipped",
    "event.failed": "failed",
    "event.info": "info",
    # Actions
    "action.git_init": "Initialize Git repository",
    "action.git_commit": "Commit to Git",
    "action.install": "Install dependencies",
    "action.detail": "Detail: {detail}",
    # Doctor
    "doctor.hint.label": "Hints",
    "doctor.python.name": "Python",
    "doctor.python.hint": "easy-tgbot requires Python 3.12 or newer",
    "doctor.python.version": "Python {version}",
    "doctor.python.ok": "Python {version} installed",
    "doctor.python.warn": "Python {version} is newer than tested versions",
    "doctor.python.fail": "Python {version} is older than required 3.12",
    "doctor.uv.name": "uv package manager",
    "doctor.uv.hint": "Install uv from https://docs.astral.sh/uv/getting-started/installation/",
    "doctor.uv.ok": "uv {version} installed",
    "doctor.uv.fail": "uv is not installed",
    "doctor.git.name": "Git",
    "doctor.git.hint": "Install Git from https://git-scm.com/downloads",
    "doctor.git.ok": "Git {version} installed",
    "doctor.git.fail": "Git is not installed",
    "doctor.docker.name": "Docker",
    "doctor.docker.hint": "Install Docker for templates that require it",
    "doctor.docker.ok": "Docker {version} installed",
    "doctor.docker.warn": "Docker is not installed (required for some templates)",
    "doctor.docker.fail": "Docker is not installed",
    # Difficulty
    "difficulty.starter": "Starter",
    "difficulty.intermediate": "Intermediate",
    "difficulty.advanced": "Advanced",
    # Runtime
    "runtime.local": "Local",
    "runtime.docker": "Docker",
    # Languages
    "language.en": "English",
    "language.ru": "Русский",
    # TUI
    "tui.not_tty": "TUI requires a terminal (TTY)",
    # Errors
    "error.invalid_language": "Invalid language: {value}",
    "error.template_not_found": "Template {template} not found",
    "error.invalid_option": "Invalid option: {option}",
    "error.invalid_option_syntax": "Option {option} must use the key=value format",
    "error.option_unknown": "Template {template} has no option {option}",
    "error.option_invalid": "Option {option} expects {expected}",
    "error.destination_exists": "Destination {destination} already exists and is not empty",
    "error.destination_not_empty": "Destination {destination} is not empty",
    "error.destination_not_directory": "Destination {destination} is not a directory",
    "error.destination_symlink": "Destination {destination} is a symlink",
    "error.invalid_package_name": "Package name {package} is invalid",
    "error.invalid_project_name": "Project name {name} is invalid",
    "error.git_failed": "Git operation failed: {error}",
    "error.install_failed": "Dependency installation failed: {error}",
    "error.generation_failed": "Failed to generate project: {error}",
}

# Russian translations
_RU = {
    # CLI
    "cli.error": "Ошибка",
    "cli.creating": "Создание {name} из шаблона {template}",
    "cli.result.ready": "Ваш бот готов!",
    "cli.result.ready_warnings": "Ваш бот готов (с предупреждениями)",
    "cli.result.location": "Расположение",
    "cli.result.template": "Шаблон",
    "cli.result.package": "Пакет",
    "cli.result.language": "Язык",
    "cli.next_steps": "Следующие шаги",
    "cli.next_step.env": "Укажите BOT_TOKEN в {path}",
    "cli.files.title": "Файлы для создания",
    "cli.dry_run.title": "Тестовый режим: файлы не будут созданы",
    "cli.doctor.title": "Проверка системы",
    "cli.doctor.col.check": "Проверка",
    "cli.doctor.col.status": "Статус",
    "cli.doctor.col.details": "Детали",
    "cli.doctor.attention": "Пожалуйста, устраните проблемы выше перед использованием easy-tgbot.",
    "cli.doctor.optional_missing": "Все необходимые проверки пройдены. Некоторые опциональные возможности отсутствуют.",
    "cli.doctor.ready": "Все проверки пройдены!",
    "cli.templates.title": "Доступные шаблоны",
    "cli.templates.col.id": "ID",
    "cli.templates.col.name": "Название",
    "cli.templates.col.level": "Уровень",
    "cli.templates.col.runtime": "Среда",
    "cli.templates.col.tagline": "Описание",
    "cli.templates.hint": "Используйте 'easy-tgbot templates show <id>' для деталей",
    "cli.template.highlights": "Особенности",
    "cli.template.tags": "Теги",
    "cli.template.options": "Опции",
    "cli.template.options.none": "Нет опций",
    "cli.template.default": "по умолчанию",
    "cli.template.usage": "easy-tgbot new ./мой-бот -t {id} --package {example}",
    # Commands
    "cmd.root.help": "Создавайте готовые к продакшену Telegram-боты за секунды",
    "cmd.new.help": "Создать новый проект бота",
    "cmd.templates.help": "Управление шаблонами",
    "cmd.templates.list.help": "Список доступных шаблонов",
    "cmd.templates.show.help": "Показать детали шаблона",
    "cmd.doctor.help": "Проверить локальную среду",
    "cmd.tui.help": "Открыть интерактивный терминальный интерфейс",
    # Options
    "opt.lang.help": "Установить язык проекта (en, ru)",
    "opt.json.help": "Вывести результаты в формате JSON",
    "new.arg.destination.help": "Каталог для нового проекта",
    "new.opt.template.help": "Используемый шаблон",
    "new.opt.name.help": "Название проекта",
    "new.opt.package.help": "Имя Python-пакета",
    "new.opt.language.help": "Язык проекта (en, ru)",
    "new.opt.git.help": "Инициализировать Git-репозиторий",
    "new.opt.install.help": "Установить зависимости с 'uv sync'",
    "new.opt.dry_run.help": "Показать, что будет сделано, без записи файлов",
    "new.opt.option.help": "Установить опцию шаблона (ключ=значение)",
    "templates.show.arg.template.help": "ID шаблона для показа",
    # Stages
    "stage.validate": "Проверка запроса",
    "stage.render": "Рендеринг шаблона",
    "stage.write": "Запись файлов проекта",
    "stage.git_init": "Инициализация Git",
    "stage.install": "Установка зависимостей",
    "stage.git_commit": "Коммит в Git",
    # Events
    "event.started": "начато",
    "event.succeeded": "готово",
    "event.skipped": "пропущено",
    "event.failed": "ошибка",
    "event.info": "инфо",
    # Actions
    "action.git_init": "Инициализация Git-репозитория",
    "action.git_commit": "Коммит в Git",
    "action.install": "Установка зависимостей",
    "action.detail": "Детали: {detail}",
    # Doctor
    "doctor.hint.label": "Советы",
    "doctor.python.name": "Python",
    "doctor.python.hint": "easy-tgbot требует Python 3.12 или новее",
    "doctor.python.version": "Python {version}",
    "doctor.python.ok": "Python {version} установлен",
    "doctor.python.warn": "Python {version} новее протестированных версий",
    "doctor.python.fail": "Python {version} старше требуемого 3.12",
    "doctor.uv.name": "Менеджер пакетов uv",
    "doctor.uv.hint": "Установите uv с https://docs.astral.sh/uv/getting-started/installation/",
    "doctor.uv.ok": "uv {version} установлен",
    "doctor.uv.fail": "uv не установлен",
    "doctor.git.name": "Git",
    "doctor.git.hint": "Установите Git с https://git-scm.com/downloads",
    "doctor.git.ok": "Git {version} установлен",
    "doctor.git.fail": "Git не установлен",
    "doctor.docker.name": "Docker",
    "doctor.docker.hint": "Установите Docker для шаблонов, которые требуют его",
    "doctor.docker.ok": "Docker {version} установлен",
    "doctor.docker.warn": "Docker не установлен (требуется для некоторых шаблонов)",
    "doctor.docker.fail": "Docker не установлен",
    # Difficulty
    "difficulty.starter": "Начальный",
    "difficulty.intermediate": "Средний",
    "difficulty.advanced": "Продвинутый",
    # Runtime
    "runtime.local": "Локальный",
    "runtime.docker": "Docker",
    # Languages
    "language.en": "English",
    "language.ru": "Русский",
    # TUI
    "tui.not_tty": "TUI требует терминал (TTY)",
    # Errors
    "error.invalid_language": "Неверный язык: {value}",
    "error.template_not_found": "Шаблон {template} не найден",
    "error.invalid_option": "Неверная опция: {option}",
    "error.invalid_option_syntax": "Опция {option} должна использовать формат ключ=значение",
    "error.option_unknown": "Шаблон {template} не имеет опции {option}",
    "error.option_invalid": "Опция {option} ожидает {expected}",
    "error.destination_exists": "Назначение {destination} уже существует и не пусто",
    "error.destination_not_empty": "Назначение {destination} не пусто",
    "error.destination_not_directory": "Назначение {destination} не является каталогом",
    "error.destination_symlink": "Назначение {destination} является символической ссылкой",
    "error.invalid_package_name": "Имя пакета {package} неверно",
    "error.invalid_project_name": "Имя проекта {name} неверно",
    "error.git_failed": "Ошибка Git операции: {error}",
    "error.install_failed": "Ошибка установки зависимостей: {error}",
    "error.generation_failed": "Ошибка генерации проекта: {error}",
}


class I18n:
    """Localization manager for easy-tgbot."""

    def __init__(self, locale: str) -> None:
        self.locale = locale
        self._translations = {
            "en": _EN,
            "ru": _RU,
        }

    def get(self, key: str, **kwargs: Any) -> str:
        """Get a translated string for the current locale."""
        translations = self._translations.get(self.locale, _EN)
        template = translations.get(key, key)
        
        # Simple template substitution
        if kwargs:
            try:
                return template.format(**kwargs)
            except (KeyError, ValueError):
                return template
        
        return template

    def t(self, key: str, **kwargs: Any) -> Text:
        """Get a translated Text object for the current locale."""
        return Text(self.get(key, **kwargs))


# Global i18n instance
_i18n: I18n | None = None


def init_i18n(locale: Locale) -> None:
    """Initialize the global i18n instance."""
    global _i18n
    _i18n = I18n(locale)


def t(key: str, locale: str | None = None, **kwargs: Any) -> str:
    """Get a translated string for the current locale."""
    if _i18n is None or (locale is not None and _i18n.locale != locale):
        from easy_tgbot.locale import detect_locale
        init_i18n(detect_locale(locale) if locale else "en")
    return _i18n.get(key, **kwargs)


def describe_action(action: Any, locale: Locale) -> str:
    """Describe a post-generation action for display."""
    init_i18n(locale)
    action_name = f"action.{action.action}"
    action_text = t(action_name)
    
    if action.status == "failed":
        return f"{action_text} failed"
    elif action.status == "skipped":
        return f"{action_text} skipped"
    else:
        return action_text


def option_default_label(template: Any, option_key: str, locale: Locale) -> str:
    """Get the default label for an option."""
    init_i18n(locale)
    option = next((opt for opt in template.options if opt.key == option_key), None)
    if option is None:
        return ""
    
    if option.default is None:
        return t("cli.template.none", locale)
    elif isinstance(option.default, bool):
        return "yes" if option.default else "no"
    else:
        return str(option.default)


def translate_error(error: Exception, locale: Locale) -> str:
    """Translate an error message to the current locale."""
    init_i18n(locale)
    
    if isinstance(error, InvalidProjectError):
        error_key = f"error.{error.code}"
        error_template = t(error_key, locale)
        
        # For InvalidProjectError, we don't have context, so just return the template
        return error_template
    
    # For other errors, return the error message
    return str(error)