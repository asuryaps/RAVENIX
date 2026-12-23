"""Interactive numbered terminal menu engine using Rich and Questionary."""
from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass
import questionary
from rich.table import Table
from core.theme import console, print_error, print_warning, show_banner

ToolAction = Callable[[], None]

@dataclass(frozen=True)
class ToolItem:
    name: str
    description: str
    action: ToolAction

@dataclass(frozen=True)
class CategoryMenu:
    name: str
    description: str
    tools: list[ToolItem]

def _ask_number(prompt: str, max_value: int, allow_back: bool = False) -> int | None:
    hint = f"0 to {'back' if allow_back else 'exit'}"
    raw = questionary.text(f"{prompt} ({hint}):", qmark=">").ask()
    if raw is None:
        return None
    raw = raw.strip()
    if not raw.isdigit():
        print_warning("Please enter a valid number.")
        return -1
    choice = int(raw)
    if choice < 0 or choice > max_value:
        print_warning(f"Please choose a number between 0 and {max_value}.")
        return -1
    return choice

def run_category_menu(category: CategoryMenu) -> None:
    while True:
        console.clear()
        show_banner(f"Module: {category.name}")
        table = Table(show_header=True, header_style="brand", border_style="grey37")
        table.add_column("#", style="brand", width=4, justify="right")
        table.add_column("Tool", style="title")
        table.add_column("Description", style="muted")
        for idx, tool in enumerate(category.tools, start=1):
            table.add_row(str(idx), tool.name, tool.description)
        table.add_row("0", "Back", "Return to main menu")
        console.print(table)
        choice = _ask_number("Select tool", len(category.tools), allow_back=True)
        if choice is None or choice == 0:
            return
        if choice == -1:
            continue
        selected = category.tools[choice - 1]
        console.print()
        try:
            selected.action()
        except KeyboardInterrupt:
            print_warning("Operation cancelled by user.")
        except Exception as exc:
            print_error(f"Error: {exc}")
        console.print()
        questionary.press_any_key_to_continue(message="Press any key to return to the menu...").ask()

def run_main_menu(categories: list[CategoryMenu]) -> None:
    while True:
        console.clear()
        show_banner()
        table = Table(show_header=True, header_style="brand", border_style="grey37")
        table.add_column("#", style="brand", width=4, justify="right")
        table.add_column("Category", style="title")
        table.add_column("Description", style="muted")
        for idx, cat in enumerate(categories, start=1):
            table.add_row(str(idx), cat.name, cat.description)
        table.add_row("0", "Exit", "Quit RAVENIX")
        console.print(table)
        choice = _ask_number("Select category", len(categories), allow_back=False)
        if choice is None or choice == 0:
            console.print("\n[muted]Exiting RAVENIX. Stay authorized.[/muted]")
            return
        if choice == -1:
            continue
        run_category_menu(categories[choice - 1])
