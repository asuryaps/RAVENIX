from __future__ import annotations
import socket
import dns.resolver
import questionary
from rich.table import Table
from core.menu import CategoryMenu, ToolItem
from core.theme import console, print_error, print_success, print_warning
from core.utils import extract_hostname, is_valid_ip

def dns_lookup() -> None:
    raw = questionary.text("Enter domain:").ask()
    if not raw: return
    domain = extract_hostname(raw)
    t = Table(title=f"DNS: {domain}", border_style="grey37")
    t.add_column("Type", style="brand"); t.add_column("Value")
    for rt in ("A", "AAAA", "MX", "NS", "TXT", "CNAME"):
        try:
            for r in dns.resolver.resolve(domain, rt, lifetime=5.0): t.add_row(rt, r.to_text())
        except Exception: continue
    console.print(t)

def reverse_dns() -> None:
    raw = questionary.text("Enter IP:").ask()
    if not raw or not is_valid_ip(raw): print_error("Invalid IP"); return
    try: print_success(f"PTR: {socket.gethostbyaddr(raw.strip())[0]}")
    except socket.herror as exc: print_warning(str(exc))

def get_category() -> CategoryMenu:
    return CategoryMenu("DNS", "A, AAAA, MX, NS, TXT, CNAME and Reverse DNS", [
        ToolItem("DNS Record Lookup", "Query standard DNS records", dns_lookup),
        ToolItem("Reverse DNS (PTR)", "Resolve IP to hostname", reverse_dns),
    ])
