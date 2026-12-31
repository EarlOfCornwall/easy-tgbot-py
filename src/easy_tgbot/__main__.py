"""Entry point for easy-tgbot package."""

from __future__ import annotations

import sys

from easy_tgbot.cli import main
from easy_tgbot.tui.app import run_tui


def run_tui_entry() -> None:
    """Run the TUI application."""
    run_tui()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "tui":
        run_tui_entry()
    else:
        main()