"""Terminal User Interface for easy-tgbot using Textual."""

from __future__ import annotations

import asyncio
from dataclasses import asdict
from pathlib import Path

from textual import on, work
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.css.query import NoMatches
from textual.screen import Screen
from textual.widgets import (
    Button,
    Footer,
    Header,
    Input,
    Label,
    LoadingIndicator,
    OptionList,
    Select,
    Static,
    TextArea,
)
from textual.widgets.option_list import Option

from easy_tgbot import create_project, list_templates
from easy_tgbot.core.errors import EasyTgBotError, InvalidProjectError
from easy_tgbot.core.models import GenerationEvent, GenerationResult, ProjectRequest
from easy_tgbot.i18n import t
from easy_tgbot.locale import Locale, detect_locale


class HomeScreen(Screen):
    """Home screen with welcome message and main actions."""

    def compose(self) -> ComposeResult:
        yield Container(
            Static("🤖 easy-tgbot", classes="title"),
            Static("Create production-ready Telegram bots in seconds", classes="subtitle"),
            Container(
                Button("Create New Bot", id="create-btn", variant="primary"),
                Button("View Templates", id="templates-btn"),
                Button("System Check", id="doctor-btn"),
                classes="actions",
            ),
            Container(
                Static("Language:", classes="label"),
                Select(
                    [
                        ("English", "en"),
                        ("Русский", "ru"),
                    ],
                    id="lang-select",
                    value="en",
                ),
                classes="language",
            ),
            classes="home",
        )

    @on(OptionList.OptionSelected)
    def on_language_change(self, event: OptionList.OptionSelected) -> None:
        """Handle language selection."""
        lang = event.option.value
        self.app.locale = detect_locale(lang)
        # Refresh the screen with new language
        self.app.push_screen("home")

    @on(Button.Pressed, "#create-btn")
    def on_create_new_bot(self) -> None:
        """Navigate to template selection."""
        self.app.push_screen("templates")

    @on(Button.Pressed, "#templates-btn")
    def on_view_templates(self) -> None:
        """Show template list."""
        self.app.push_screen("templates")

    @on(Button.Pressed, "#doctor-btn")
    def on_system_check(self) -> None:
        """Navigate to system check."""
        self.app.push_screen("doctor")


class TemplatesScreen(Screen):
    """Template selection screen."""

    def compose(self) -> ComposeResult:
        yield Container(
            Header(),
            Container(
                Static("Select a Template", classes="title"),
                OptionList(id="template-list"),
                Container(
                    Button("Back", id="back-btn"),
                    Button("Next", id="next-btn", variant="primary", disabled=True),
                    classes="navigation",
                ),
                classes="template-container",
            ),
            id="templates-screen",
        )

    def on_mount(self) -> None:
        """Load templates when the screen is mounted."""
        self.load_templates()

    @work(exclusive=True)
    async def load_templates(self) -> None:
        """Load templates in the background."""
        try:
            templates = list_templates()
            self.app.templates = templates
            self.call_from_thread(self.update_template_list, templates)
        except Exception as e:
            self.call_from_thread(self.show_error, str(e))

    def update_template_list(self, templates: list) -> None:
        """Update the template list with loaded templates."""
        template_list = self.query_one("#template-list", OptionList)
        template_list.clear_options()
        
        for template in templates:
            option = Option(
                f"{template.name} ({template.difficulty})",
                id=template.id,
                description=template.tagline.get(self.app.locale),
            )
            template_list.add_option(option)
        
        if template_list.option_count > 0:
            template_list.highlighted = 0

    @on(OptionList.OptionSelected)
    def on_template_selected(self, event: OptionList.OptionSelected) -> None:
        """Handle template selection."""
        self.app.selected_template = event.option.id
        next_btn = self.query_one("#next-btn", Button)
        next_btn.disabled = False

    @on(Button.Pressed, "#back-btn")
    def on_back(self) -> None:
        """Go back to home screen."""
        self.app.pop_screen()

    @on(Button.Pressed, "#next-btn")
    def on_next(self) -> None:
        """Navigate to configuration screen."""
        if self.app.selected_template:
            self.app.push_screen("configure")


class ConfigureScreen(Screen):
    """Project configuration screen."""

    def compose(self) -> ComposeResult:
        yield Container(
            Header(),
            Container(
                Static("Configure Your Bot", classes="title"),
                Container(
                    Static("Project Name:", classes="label"),
                    Input(placeholder="My Awesome Bot", id="project-name"),
                    classes="input-group",
                ),
                Container(
                    Static("Package Name:", classes="label"),
                    Input(placeholder="my_awesome_bot", id="package-name"),
                    classes="input-group",
                ),
                Container(
                    Static("Destination:", classes="label"),
                    Input(placeholder="./my-bot", id="destination"),
                    classes="input-group",
                ),
                Container(
                    Static("Options:", classes="label"),
                    Static("No options available", id="options"),
                    classes="options-group",
                ),
                Container(
                    Static("Git:", classes="label"),
                    Select(
                        [("Initialize Git Repository", "true"), ("Skip Git", "false")],
                        id="git-select",
                        value="true",
                    ),
                    classes="input-group",
                ),
                Container(
                    Static("Install Dependencies:", classes="label"),
                    Select(
                        [("Install Dependencies", "true"), ("Skip Installation", "false")],
                        id="install-select",
                        value="false",
                    ),
                    classes="input-group",
                ),
                Container(
                    Button("Back", id="back-btn"),
                    Button("Generate", id="generate-btn", variant="primary"),
                    classes="navigation",
                ),
                classes="config-container",
            ),
            id="configure-screen",
        )

    def on_mount(self) -> None:
        """Set up the screen with selected template info."""
        if self.app.selected_template:
            template = next((t for t in self.app.templates if t.id == self.app.selected_template), None)
            if template:
                self.query_one("#options", Static).update(
                    "\n".join(f"• {opt.key}: {opt.label.get(self.app.locale)}" for opt in template.options)
                )

    @on(Button.Pressed, "#back-btn")
    def on_back(self) -> None:
        """Go back to template selection."""
        self.app.pop_screen()

    @on(Button.Pressed, "#generate-btn")
    def on_generate(self) -> None:
        """Generate the project."""
        project_name = self.query_one("#project-name", Input).value
        package_name = self.query_one("#package-name", Input).value
        destination = self.query_one("#destination", Input).value
        git = self.query_one("#git-select", Select).value == "true"
        install = self.query_one("#install-select", Select).value == "true"
        
        # Validate inputs
        if not project_name:
            self.notify("Please enter a project name", severity="warning")
            return
        
        if not package_name:
            self.notify("Please enter a package name", severity="warning")
            return
        
        if not destination:
            self.notify("Please enter a destination path", severity="warning")
            return
        
        # Convert destination to absolute path
        destination_path = Path(destination).expanduser().resolve()
        
        # Store configuration
        self.app.project_config = {
            "project_name": project_name,
            "package_name": package_name,
            "destination": destination_path,
            "git": git,
            "install": install,
        }
        
        # Show generation screen
        self.app.push_screen("generating")


class GeneratingScreen(Screen):
    """Project generation screen with progress."""

    def compose(self) -> ComposeResult:
        yield Container(
            Header(),
            Container(
                Static("Generating Your Bot", classes="title"),
                LoadingIndicator(),
                Static("Please wait...", id="status"),
                id="generating-container",
            ),
            id="generating-screen",
        )

    def on_mount(self) -> None:
        """Start the generation process."""
        self.generate_project()

    @work
    async def generate_project(self) -> None:
        """Generate the project in the background."""
        try:
            config = self.app.project_config
            template_id = self.app.selected_template
            
            def on_event(event: GenerationEvent) -> None:
                self.call_from_thread(self.update_status, event)
            
            result = await asyncio.to_thread(
                create_project,
                template=template_id,
                destination=config["destination"],
                project_name=config["project_name"],
                package_name=config["package_name"],
                language=self.app.locale,
                git=config["git"],
                install=config["install"],
                on_event=on_event,
            )
            
            self.call_from_thread(self.on_generation_complete, result)
            
        except Exception as e:
            self.call_from_thread(self.on_generation_error, str(e))

    def update_status(self, event: GenerationEvent) -> None:
        """Update the status message."""
        status_text = f"Status: {event.stage} - {event.status}"
        if event.detail:
            status_text += f" ({event.detail})"
        
        self.query_one("#status", Static).update(status_text)

    def on_generation_complete(self, result: GenerationResult) -> None:
        """Handle successful generation."""
        self.app.generation_result = result
        self.app.push_screen("result")

    def on_generation_error(self, error: str) -> None:
        """Handle generation error."""
        self.notify(f"Error: {error}", severity="error")
        self.app.pop_screen()


class ResultScreen(Screen):
    """Generation result screen."""

    def compose(self) -> ComposeResult:
        yield Container(
            Header(),
            Container(
                Static("Generation Complete!", classes="title"),
                Static(
                    "Your bot has been successfully created!" if self.app.generation_result.ok 
                    else "Generation completed with warnings",
                    id="result-status",
                ),
                Container(
                    Static("Location:", classes="label"),
                    Static(str(self.app.generation_result.destination), id="location"),
                    classes="info-group",
                ),
                Container(
                    Static("Next Steps:", classes="label"),
                    Static("1. Set BOT_TOKEN in .env", id="step1"),
                    Static("2. cd to the project directory", id="step2"),
                    Static("3. Run 'uv sync --locked'", id="step3"),
                    Static("4. Run your bot with 'uv run <package_name>'", id="step4"),
                    classes="steps-group",
                ),
                Container(
                    Button("Create Another", id="another-btn"),
                    Button("Exit", id="exit-btn", variant="primary"),
                    classes="navigation",
                ),
                classes="result-container",
            ),
            id="result-screen",
        )

    @on(Button.Pressed, "#another-btn")
    def on_create_another(self) -> None:
        """Start over with a new project."""
        self.app.project_config = {}
        self.app.selected_template = None
        self.app.generation_result = None
        self.app.pop_screen()
        self.app.pop_screen()
        self.app.push_screen("home")

    @on(Button.Pressed, "#exit-btn")
    def on_exit(self) -> None:
        """Exit the application."""
        self.app.exit()


class DoctorScreen(Screen):
    """System check screen."""

    def compose(self) -> ComposeResult:
        yield Container(
            Header(),
            Container(
                Static("System Check", classes="title"),
                Static("Checking your environment...", id="status"),
                id="doctor-container",
            ),
            id="doctor-screen",
        )

    def on_mount(self) -> None:
        """Run the system check."""
        self.run_doctor_check()

    @work
    async def run_doctor_check(self) -> None:
        """Run the system check in the background."""
        try:
            from easy_tgbot.core.doctor import check_environment, required_checks_pass
            
            checks = await asyncio.to_thread(check_environment)
            ready = required_checks_pass(checks)
            
            self.call_from_thread(self.update_doctor_results, checks, ready)
            
        except Exception as e:
            self.call_from_thread(self.show_error, str(e))

    def update_doctor_results(self, checks: list, ready: bool) -> None:
        """Update the doctor results."""
        container = self.query_one("#doctor-container", Container)
        container.remove_children()
        
        status_text = "✅ All checks passed!" if ready else "❌ Some checks failed"
        container.add(Static(status_text, id="status"))
        
        for check in checks:
            status_icon = "✅" if check.status == "ok" else "❌" if check.status == "fail" else "⚠️"
            container.add(
                Static(f"{status_icon} {check.id}: {check.detail}", classes=f"check-{check.status}")
            )
        
        container.add(
            Container(
                Button("Back", id="back-btn"),
                classes="navigation",
            )
        )

    @on(Button.Pressed, "#back-btn")
    def on_back(self) -> None:
        """Go back to home screen."""
        self.app.pop_screen()


class EasyTgBotApp(App[None]):
    """Main application class."""

    CSS_PATH = "app.tcss"
    
    BINDINGS = [
        ("ctrl+q", "quit", "Quit"),
        ("ctrl+h", "home", "Home"),
    ]
    
    def __init__(self, locale: str = "en") -> None:
        super().__init__()
        self.locale = detect_locale(locale)
        self.templates = []
        self.selected_template = None
        self.project_config = {}
        self.generation_result = None

    def compose(self) -> ComposeResult:
        yield Header()
        yield HomeScreen()
        yield Footer()

    def action_quit(self) -> None:
        """Quit the application."""
        self.exit()

    def action_home(self) -> None:
        """Go to home screen."""
        self.pop_screen_to_root()
        self.push_screen("home")

    def notify(self, message: str, severity: str = "information") -> None:
        """Show a notification."""
        try:
            notification = self.query_one(".notification")
            notification.update(message)
            notification.set_class(severity, "notification")
            notification.display = True
        except NoMatches:
            # Create a new notification if none exists
            notification = Static(message, classes=f"notification {severity}")
            self.mount(notification)


def run_tui(locale: str = "en") -> None:
    """Run the TUI application."""
    app = EasyTgBotApp(locale)
    app.run()