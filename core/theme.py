"""Terminal theme, colors, and Termux-friendly ASCII banner for RAVENIX."""
from __future__ import annotations
from rich.console import Console
from rich.panel import Panel
from rich.theme import Theme

RAVENIX_THEME = Theme({
    "brand": "bold #dc143c",
    "title": "bold white",
    "muted": "grey62",
    "success": "bold green",
    "warning": "bold yellow",
    "error": "bold #ff3b30",
    "info": "white",
})
console = Console(theme=RAVENIX_THEME)
LOGO_COMPACT = "╦═╗╔═╗╦  ╦╔═╗╔╗╔╦═╗ ╦\n╠╦╝╠═╣╚╗╔╝║╣ ║║║║╔╩╦╝\n╩╚═╩ ╩ ╚╝ ╚═╝╝╚╝╩╩ ╚═"

def show_banner(subtitle: str = "Universal Cybersecurity CLI Toolkit") -> None:
    width = console.size.width
    header = "[brand]RAVENIX[/brand]" if width < 42 else f"[brand]{LOGO_COMPACT}[/brand]"
    console.print(Panel(f"{header}\n[muted]{subtitle}[/muted]", border_style="#dc143c", padding=(0, 1)))

def print_success(message: str) -> None:
    console.print(f"[success][+][/success] {message}")

def print_warning(message: str) -> None:
    console.print(f"[warning][!][/warning] {message}")

def print_error(message: str) -> None:
    console.print(f"[error][-][/error] {message}")

def print_info(message: str) -> None:
    console.print(f"[brand][*][/brand] {message}")
