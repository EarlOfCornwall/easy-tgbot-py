"""Command line interface for easy-tgbot (Typer + Rich)."""

import json
import sys
from collections.abc import Sequence
from dataclasses import asdict
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.padding import Padding
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from easy_tgbot import __version__
from easy_tgbot.core.doctor import check_environment, required_checks_pass
from easy_tgbot.core.errors import EasyTgBotError, InvalidProjectError
from easy_tgbot.core.generator import create_project
from easy_tgbot.core.models import (
    EventStatus,
    GenerationEvent,
    GenerationResult,
    OptionValue,
    Stage,
)
from easy_tgbot.core.registry import get_template, list_templates
from easy_tgbot.i18n import (
    describe_action,
    option_default_label,
    t,
    translate_error,
)
from easy_tgbot.locale import Locale, detect_locale, parse_locale

_EVENT_STYLE: dict[EventStatus, tuple[str, str]] = {
    "succeeded": ("✓", "green"),
    "failed": ("✗", "red"),
    "skipped": ("-", "yellow"),
    "info": ("i", "cyan"),
    "started": ("...", "cyan"),
}
_EVENT_STAGES: tuple[Stage, ...] = (
    "validate",
    "render",
    "write",
    "git_init",
    "install",
    "git_commit",
)
_EXCEPTION_STAGES: frozenset[Stage] = frozenset({"validate", "render", "write"})


def _console(*, stderr: bool = False) -> Console:
    return Console(stderr=stderr, highlight=False, markup=True)


def _scan_language(argv: Sequence[str]) -> str | None:
    """Find ``--lang`` before Typer builds localized help texts."""
    for index, token in enumerate(argv):
        if token == "--lang" and index + 1 < len(argv):
            return argv[index + 1]
        if token.startswith("--lang="):
            return token.split("=", 1)[1]
    return None


def _is_tty() -> bool:
    return bool(sys.stdin.isatty() and sys.stdout.isatty())


def _launch_tui(locale: Locale) -> None:
    from easy_tgbot.tui.app import run_tui

    run_tui(locale)


def _print_error(message: str, *, json_output: bool = False, code: str = "error") -> None:
    if json_output:
        typer.echo(
            json.dumps({"ok": False, "error": {"code": code, "message": message}}, ensure_ascii=False)
        )
    else:
        _console(stderr=True).print(f"[bold red]x {t('cli.error')}:[/bold red] {message}")


def _abort(
    error: Exception,
    locale: Locale,
    *,
    json_output: bool = False,
    exit_code: int | None = None,
) -> None:
    code = exit_code if exit_code is not None else (2 if isinstance(error, InvalidProjectError) else 1)
    error_code = error.code if isinstance(error, InvalidProjectError) else type(error).__name__
    _print_error(translate_error(error, locale), json_output=json_output, code=error_code)
    raise typer.Exit(code)


def _parse_bool(raw: str) -> bool:
    normalized = raw.strip().lower()
    if normalized in {"1", "true", "yes", "on", "y"}:
        return True
    if normalized in {"0", "false", "no", "off", "n"}:
        return False
    raise ValueError(raw)


def _parse_options(
    template_id: str, raw_options: Sequence[str] | None
) -> dict[str, OptionValue]:
    parsed: dict[str, OptionValue] = {}
    template = get_template(template_id)
    specs = {option.key: option for option in template.options}
    for item in raw_options or []:
        if "=" not in item:
            raise InvalidProjectError(
                "options", "option_syntax", f"Option {item!r} must use the key=value format."
            )
        key, raw_value = (part.strip() for part in item.split("=", 1))
        spec = specs.get(key)
        if spec is None:
            raise InvalidProjectError(
                "options",
                "option_unknown",
                f"Template {template.id!r} has no option {key!r}.",
            )
        if spec.type == "bool":
            try:
                parsed[key] = _parse_bool(raw_value)
            except ValueError as exc:
                raise InvalidProjectError(
                    "options",
                    "option_invalid",
                    f"Option {key!r} expects true or false.",
                ) from exc
        else:
            parsed[key] = raw_value
    return parsed


def _print_template_details(template_id: str, locale: Locale) -> None:
    template = get_template(template_id)
    console = _console()
    title = Text(template.name, style="bold")
    title.append(f"  ·  {template.id}", style="dim")
    console.print()
    console.print(Padding(title, (0, 1)))
    console.print(
        Padding(
            f"[dim]{t('difficulty.' + template.difficulty, locale)} · "
            f"{t('runtime.' + template.runtime, locale)}[/dim]",
            (0, 1),
        )
    )
    console.print(Padding(f"[italic]{template.tagline.get(locale)}[/italic]", (1, 1)))
    console.print(Padding(template.description.get(locale), (1, 1)))
    console.print()
    console.print(Padding(f"[bold]{t('cli.template.highlights', locale)}[/bold]", (0, 1)))
    for item in template.highlights.get(locale):
        console.print(Padding(f"[cyan]•[/cyan] {item}", (0, 2)))
    console.print()
    console.print(
        Padding(
            f"[bold]{t('cli.template.tags', locale)}:[/bold] " + " · ".join(template.tags),
            (0, 1),
        )
    )
    console.print()
    console.print(Padding(f"[bold]{t('cli.template.options', locale)}[/bold]", (0, 1)))
    if not template.options:
        console.print(Padding(f"[dim]{t('cli.template.options.none', locale)}[/dim]", (0, 2)))
    else:
        for option in template.options:
            label = option.label.get(locale)
            default = option_default_label(template, option.key, locale)
            line = f"[cyan]{option.key}[/cyan] — {label} [dim]({t('cli.template.default', locale)}: {default})[/dim]"
            console.print(Padding(line, (0, 2)))
            if option.help is not None:
                console.print(Padding(f"[dim]{option.help.get(locale)}[/dim]", (0, 4)))
    console.print()
    example = f"{template.id}-bot"
    console.print(
        Padding(
            f"[green]{t('cli.template.usage', locale, example=example, id=template.id)}[/green]",
            (0, 1),
        )
    )
    console.print()


def build_app(locale: Locale) -> typer.Typer:
    """Build a fully localized Typer application."""
    app = typer.Typer(
        name="easy-tgbot",
        help=t("cmd.root.help", locale),
        no_args_is_help=False,
        invoke_without_command=True,
        add_completion=True,
        context_settings={"help_option_names": ["-h", "--help"]},
    )
    templates_app = typer.Typer(
        name="templates",
        help=t("cmd.templates.help", locale),
        no_args_is_help=True,
        invoke_without_command=True,
        add_completion=False,
    )

    def _version_callback(value: bool) -> None:
        if value:
            typer.echo(f"easy-tgbot {__version__}")
            raise typer.Exit()

    @app.callback()
    def _root(
        ctx: typer.Context,
        lang: Annotated[
            str | None, typer.Option("--lang", help=t("opt.lang.help", locale))
        ] = None,
        version: Annotated[
            bool,
            typer.Option(
                "--version",
                callback=_version_callback,
                is_eager=True,
                help=t("version.help", locale),
            ),
        ] = False,
    ) -> None:
        """Create production-ready Telegram bots in seconds."""
        del lang, version
        if ctx.invoked_subcommand is None:
            if _is_tty():
                _launch_tui(locale)
            else:
                typer.echo(ctx.get_help())

    @app.command("new", help=t("cmd.new.help", locale))
    def new_command(
        destination: Annotated[Path, typer.Argument(help=t("new.arg.destination.help", locale))],
        template: Annotated[
            str, typer.Option("--template", "-t", help=t("new.opt.template.help", locale))
        ],
        name: Annotated[
            str | None, typer.Option("--name", "-n", help=t("new.opt.name.help", locale))
        ] = None,
        package: Annotated[
            str | None, typer.Option("--package", help=t("new.opt.package.help", locale))
        ] = None,
        language: Annotated[
            str | None,
            typer.Option("--language", "-l", help=t("new.opt.language.help", locale)),
        ] = None,
        git: Annotated[
            bool, typer.Option("--git/--no-git", help=t("new.opt.git.help", locale))
        ] = True,
        install: Annotated[
            bool, typer.Option("--install/--no-install", help=t("new.opt.install.help", locale))
        ] = False,
        dry_run: Annotated[
            bool, typer.Option("--dry-run", help=t("new.opt.dry_run.help", locale))
        ] = False,
        options: Annotated[
            list[str] | None,
            typer.Option("--option", "-o", help=t("new.opt.option.help", locale)),
        ] = None,
        json_output: Annotated[
            bool, typer.Option("--json", help=t("new.opt.json.help", locale))
        ] = False,
    ) -> None:
        """Create a new bot project."""
        console = _console()
        if language is not None:
            try:
                project_language = parse_locale(language)
            except ValueError:
                _print_error(
                    t("error.invalid_language", locale, value=language),
                    json_output=json_output,
                    code="invalid_language",
                )
                raise typer.Exit(2) from None
        else:
            project_language = locale

        try:
            parsed_options = _parse_options(template, options)
        except EasyTgBotError as exc:
            _abort(exc, locale, json_output=json_output)
            return

        def on_event(event: GenerationEvent) -> None:
            if json_output:
                return
            if event.status == "started":
                if event.stage == "install":
                    console.print(
                        f"[cyan]…[/cyan] {t('stage.' + event.stage, locale)}: "
                        f"{t('event.started', locale)}"
                    )
                return
            if event.stage not in _EVENT_STAGES:
                return
            if event.status == "failed" and event.stage in _EXCEPTION_STAGES:
                return
            if event.status == "skipped" and event.detail == "disabled":
                return
            icon, color = _EVENT_STYLE[event.status]
            stage_label = t("stage." + event.stage, locale)
            status_label = t("event." + event.status, locale)
            line = f"[{color}]{icon}[/{color}] {stage_label}: {status_label}"
            if event.detail and event.detail != "disabled":
                line += f" [dim]({event.detail})[/dim]"
            console.print(line)

        if not json_output:
            console.print()
            console.print(
                f"[bold]{t('cli.creating', locale, name=name or destination.name, template=template)}[/bold]"
            )
            console.print()

        try:
            result = create_project(
                template=template,
                destination=destination,
                project_name=name,
                package_name=package,
                language=project_language,
                options=parsed_options,
                git=git,
                install=install,
                dry_run=dry_run,
                on_event=on_event,
            )
        except EasyTgBotError as exc:
            _abort(exc, locale, json_output=json_output)
            return

        if json_output:
            typer.echo(result.model_dump_json(indent=2))
        else:
            _print_result(result, locale, console)
        if not result.ok:
            raise typer.Exit(1)

    @templates_app.command("list")
    def templates_list(
        json_output: Annotated[
            bool, typer.Option("--json", help=t("opt.json.help", locale))
        ] = False,
    ) -> None:
        """List available templates."""
        templates = list_templates()
        if json_output:
            typer.echo(
                json.dumps(
                    [item.model_dump(mode="json") for item in templates],
                    ensure_ascii=False,
                    indent=2,
                )
            )
            return
        console = _console()
        table = Table(title=t("cli.templates.title", locale), title_style="bold", header_style="bold")
        table.add_column(t("cli.templates.col.id", locale), style="cyan", no_wrap=True)
        table.add_column(t("cli.templates.col.name", locale), no_wrap=True)
        table.add_column(t("cli.templates.col.level", locale), no_wrap=True)
        table.add_column(t("cli.templates.col.runtime", locale), no_wrap=True)
        table.add_column(t("cli.templates.col.tagline", locale))
        for item in templates:
            table.add_row(
                item.id,
                item.name,
                t("difficulty." + item.difficulty, locale),
                t("runtime." + item.runtime, locale),
                item.tagline.get(locale),
            )
        console.print()
        console.print(table)
        console.print(f"[dim]{t('cli.templates.hint', locale)}[/dim]")
        console.print()

    @templates_app.command("show")
    def templates_show(
        template_id: Annotated[str, typer.Argument(help=t("templates.show.arg.template.help", locale))],
        json_output: Annotated[
            bool, typer.Option("--json", help=t("opt.json.help", locale))
        ] = False,
    ) -> None:
        """Show details of one template."""
        try:
            template = get_template(template_id)
        except EasyTgBotError as exc:
            _abort(exc, locale, json_output=json_output)
            return
        if json_output:
            typer.echo(json.dumps(template.model_dump(mode="json"), ensure_ascii=False, indent=2))
            return
        _print_template_details(template.id, locale)

    app.add_typer(templates_app, name="templates")

    @app.command("doctor", help=t("cmd.doctor.help", locale))
    def doctor_command(
        json_output: Annotated[
            bool, typer.Option("--json", help=t("opt.json.help", locale))
        ] = False,
    ) -> None:
        """Check the local environment."""
        checks = check_environment()
        ready = required_checks_pass(checks)
        has_warnings = any(check.status == "warn" for check in checks)
        if json_output:
            typer.echo(
                json.dumps(
                    {"ok": ready, "checks": [asdict(check) for check in checks]},
                    ensure_ascii=False,
                    indent=2,
                )
            )
            if not ready:
                raise typer.Exit(1)
            return

        console = _console()
        table = Table(title=t("cli.doctor.title", locale), title_style="bold", header_style="bold")
        table.add_column(t("cli.doctor.col.check", locale), no_wrap=True)
        table.add_column(t("cli.doctor.col.status", locale), no_wrap=True)
        table.add_column(t("cli.doctor.col.details", locale))
        color_for = {"ok": "green", "warn": "yellow", "fail": "red"}
        for check in checks:
            status_text = t(f"doctor.status.{check.status}", locale)
            color = color_for[check.status]
            table.add_row(
                t(f"doctor.{check.id}.name", locale),
                f"[{color}]{status_text}[/{color}]",
                check.detail,
            )
        console.print()
        console.print(table)
        hints: list[str] = []
        for check in checks:
            if check.status != "ok":
                hint_key = f"doctor.{check.id}.hint"
                hint = t(hint_key, locale)
                if not hint.startswith("doctor."):
                    hints.append(f"[yellow]•[/yellow] {t(f'doctor.{check.id}.name', locale)}: {hint}")
        if hints:
            console.print()
            console.print(f"[bold]{t('doctor.hint.label', locale)}[/bold]")
            for hint in hints:
                console.print(f"  {hint}")
        console.print()
        if not ready:
            console.print(f"[bold red]{t('cli.doctor.attention', locale)}[/bold red]")
            console.print()
            raise typer.Exit(1)
        if has_warnings:
            console.print(f"[green]{t('cli.doctor.optional_missing', locale)}[/green]")
        else:
            console.print(f"[green]{t('cli.doctor.ready', locale)}[/green]")
        console.print()

    @app.command("tui", help=t("cmd.tui.help", locale))
    def tui_command() -> None:
        """Open the interactive terminal UI."""
        if not _is_tty():
            _print_error(t("tui.not_tty", locale))
            raise typer.Exit(1)
        _launch_tui(locale)

    return app


def _print_result(result: GenerationResult, locale: Locale, console: Console) -> None:
    if result.dry_run:
        console.print(f"[bold cyan]{t('cli.dry_run.title', locale)}[/bold cyan]")
        console.print(f"[dim]{result.destination}[/dim]")
        console.print()
        console.print(f"[bold]{t('cli.files.title', locale, count=len(result.files))}[/bold]")
        for path in result.files:
            console.print(f"  [cyan]•[/cyan] {path}")
        console.print()
    else:
        ready = result.ok
        title = (
            f"[bold green]{t('cli.result.ready', locale)}[/bold green]"
            if ready
            else f"[bold yellow]{t('cli.result.ready_warnings', locale)}[/bold yellow]"
        )
        console.print()
        console.print(Panel.fit(title, border_style="green" if ready else "yellow", padding=(0, 2)))
        console.print()
        label = Text()
        label.append(f"{t('cli.result.location', locale)}: ", style="bold")
        label.append(str(result.destination))
        console.print(label)
        label = Text()
        label.append(f"{t('cli.result.template', locale)}: ", style="bold")
        label.append(result.template)
        console.print(label)
        label = Text()
        label.append(f"{t('cli.result.package', locale)}: ", style="bold")
        label.append(result.package_name)
        console.print(label)
        label = Text()
        label.append(f"{t('cli.result.language', locale)}: ", style="bold")
        label.append(t("language." + result.language, locale))
        console.print(label)

        failed = [action for action in result.actions if action.status == "failed"]
        if failed:
            console.print()
            for action in result.actions:
                if action.status == "failed":
                    console.print(
                        f"[yellow]![/yellow] {describe_action(action, locale)}"
                    )
                    if action.detail:
                        console.print(
                            f"  [dim]{t('action.detail', locale, detail=action.detail)}[/dim]"
                        )

    console.print()
    console.print(f"[bold]{t('cli.next_steps', locale)}[/bold]")
    env_path = result.destination / ".env"
    console.print(f"  [yellow]1.[/yellow] {t('cli.next_step.env', locale, path=env_path)}")
    for index, command in enumerate(result.next_steps, start=2):
        console.print(f"  [yellow]{index}.[/yellow] [cyan]{command}[/cyan]")
    console.print()


def main(argv: Sequence[str] | None = None) -> None:
    """Entry point for the ``easy-tgbot`` and ``etg`` scripts."""
    arguments = list(sys.argv[1:] if argv is None else argv)
    locale = detect_locale(_scan_language(arguments))
    app = build_app(locale)
    app(args=arguments, prog_name="easy-tgbot", standalone_mode=True)
