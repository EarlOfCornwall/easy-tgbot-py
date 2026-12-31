"""Data models used by the template engine, CLI, TUI and public API."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, computed_field, field_validator, model_validator

from easy_tgbot.locale import Locale

Difficulty = Literal["starter", "intermediate", "advanced"]
RuntimeKind = Literal["local", "docker"]
OptionKind = Literal["bool", "choice", "text"]
OptionValue = bool | str
ActionStatus = Literal["succeeded", "skipped", "failed"]
ActionName = Literal["git_init", "git_commit", "install"]
ActionReason = Literal[
    "ok",
    "disabled",
    "not_found",
    "identity_missing",
    "no_changes",
    "failed",
]
Stage = Literal["validate", "render", "write", "git_init", "install", "git_commit", "done"]
EventStatus = Literal["started", "succeeded", "skipped", "failed", "info"]

_IDENTIFIER = re.compile(r"^[a-z][a-z0-9_]*$")
_TEMPLATE_ID = re.compile(r"^[a-z][a-z0-9_-]*$")


class LocalizedText(BaseModel):
    """A piece of text available in every supported interface language."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    en: str = Field(min_length=1)
    ru: str = Field(min_length=1)

    def get(self, locale: Locale) -> str:
        return self.en if locale == "en" else self.ru


class LocalizedList(BaseModel):
    """A list of short strings available in every supported language."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    en: list[str] = Field(min_length=1)
    ru: list[str] = Field(min_length=1)

    def get(self, locale: Locale) -> list[str]:
        return self.en if locale == "en" else self.ru


class ChoiceSpec(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    value: str = Field(pattern=r"^[a-z][a-z0-9_-]*$")
    label: LocalizedText


class OptionSpec(BaseModel):
    """A template-specific question.

    Options are intentionally simple (boolean, choice or short text) so the
    TUI can render a form automatically and the CLI can accept ``-o key=value``.
    """

    model_config = ConfigDict(frozen=True, extra="forbid")

    key: str
    type: OptionKind = "text"
    label: LocalizedText
    help: LocalizedText | None = None
    default: OptionValue | None = None
    choices: list[ChoiceSpec] = Field(default_factory=list)
    placeholder: LocalizedText | None = None
    when_key: str | None = None
    when_equals: OptionValue | None = None

    @field_validator("key")
    @classmethod
    def _validate_key(cls, value: str) -> str:
        if not _IDENTIFIER.fullmatch(value) or len(value) > 40:
            raise ValueError(
                "Option key must be snake_case, start with a letter and be at most 40 characters."
            )
        return value

    @model_validator(mode="after")
    def _validate_option(self) -> OptionSpec:
        if self.when_key is not None and self.when_equals is None:
            raise ValueError(f"Option {self.key!r}: when_equals is required with when_key.")
        if self.when_key == self.key:
            raise ValueError(f"Option {self.key!r} cannot depend on itself.")

        if self.type == "bool":
            if self.choices:
                raise ValueError(f"Option {self.key!r}: boolean options cannot define choices.")
            if self.default is not None and not isinstance(self.default, bool):
                raise ValueError(f"Option {self.key!r}: default must be a boolean.")
        elif self.type == "choice":
            if not self.choices:
                raise ValueError(f"Option {self.key!r}: choice options require choices.")
            values = [choice.value for choice in self.choices]
            if len(values) != len(set(values)):
                raise ValueError(f"Option {self.key!r}: choice values must be unique.")
            if self.default is None:
                raise ValueError(f"Option {self.key!r}: choice options require a default.")
            if not isinstance(self.default, str) or self.default not in values:
                raise ValueError(f"Option {self.key!r}: default must be one of the choices.")
        else:
            if self.choices:
                raise ValueError(f"Option {self.key!r}: text options cannot define choices.")
            if self.default is not None and not isinstance(self.default, str):
                raise ValueError(f"Option {self.key!r}: default must be a string.")
            if isinstance(self.default, str) and len(self.default) > 200:
                raise ValueError(f"Option {self.key!r}: default must be at most 200 characters.")
        return self

    def resolved_default(self) -> OptionValue:
        if self.type == "bool":
            return bool(self.default) if self.default is not None else False
        if self.default is None:
            return ""
        return self.default


class TemplateSpec(BaseModel):
    """Manifest of a bundled project template (``template.toml``)."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    schema_version: Literal[1] = 1
    id: str
    name: str = Field(min_length=1, max_length=40)
    order: int = 100
    difficulty: Difficulty
    runtime: RuntimeKind = "local"
    tags: list[str] = Field(default_factory=list)
    tagline: LocalizedText
    description: LocalizedText
    highlights: LocalizedList
    options: list[OptionSpec] = Field(default_factory=list)

    @field_validator("id")
    @classmethod
    def _validate_id(cls, value: str) -> str:
        if not _TEMPLATE_ID.fullmatch(value) or len(value) > 30:
            raise ValueError(
                "Template id must use lowercase letters, digits, '-' or '_' and start with a letter."
            )
        return value

    @model_validator(mode="after")
    def _validate_options(self) -> TemplateSpec:
        seen: set[str] = set()
        for option in self.options:
            if option.key in seen:
                raise ValueError(f"Duplicate option key: {option.key!r}")
            if option.when_key is not None and option.when_key not in seen:
                raise ValueError(
                    f"Option {option.key!r} depends on {option.when_key!r}, "
                    "which must be declared before it."
                )
            seen.add(option.key)
        return self


class ProjectRequest(BaseModel):
    """Everything needed to generate a project."""

    model_config = ConfigDict(extra="forbid")

    template: str
    destination: Path
    project_name: str | None = None
    package_name: str | None = None
    description: str | None = None
    language: Locale | None = None
    options: dict[str, OptionValue] = Field(default_factory=dict)
    git: bool = True
    install: bool = False
    dry_run: bool = False

    @field_validator("destination", mode="before")
    @classmethod
    def _coerce_destination(cls, value: object) -> object:
        if isinstance(value, str):
            if not value.strip():
                raise ValueError("Destination must not be empty.")
            return Path(value).expanduser()
        return value


class ActionOutcome(BaseModel):
    """Result of a post-generation action."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    action: ActionName
    status: ActionStatus
    reason: ActionReason = "ok"
    detail: str | None = None


class GenerationEvent(BaseModel):
    """A progress event emitted while a project is being generated."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    stage: Stage
    status: EventStatus
    detail: str | None = None


class GenerationResult(BaseModel):
    """Outcome of a generation run."""

    template: str
    destination: Path
    project_name: str
    package_name: str
    description: str
    language: Locale
    files: list[str]
    actions: list[ActionOutcome] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    next_steps: list[str] = Field(default_factory=list)
    dry_run: bool = False

    @computed_field  # type: ignore[prop-decorator]
    @property
    def ok(self) -> bool:
        """``False`` when a requested post-generation action failed."""
        return not any(action.status == "failed" for action in self.actions)

    def action(self, name: str) -> ActionOutcome | None:
        for outcome in self.actions:
            if outcome.action == name:
                return outcome
        return None
