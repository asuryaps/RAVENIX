from __future__ import annotations
import socket
import psutil
import questionary
from rich.table import Table
from core.menu import CategoryMenu, ToolItem
from core.theme import console, print_error, print_info, print_success, print_warning
from core.utils import extract_hostname

def local_ip_info() -> None:
    host = socket.gethostname()
    print_info(f"Hostname: {host}")
    try:
        print_success(f"Local IP: {socket.gethostbyname(host)}")
    except socket.gaierror as exc:
        print_warning(str(exc))

def network_interfaces() -> None:
    t = Table(title="Network Interfaces", border_style="grey37")
    t.add_column("Interface", style="brand"); t.add_column("Family"); t.add_column("Address")
    for iface, addrs in psutil.net_if_addrs().items():
        for a in addrs:
            if a.family == socket.AF_INET: t.add_row(iface, "IPv4", a.address)
            elif a.family == socket.AF_INET6: t.add_row(iface, "IPv6", a.address.split("%")[0])
    console.print(t)

def connectivity_checker() -> None:
    host = extract_hostname(questionary.text("Host (default 1.1.1.1):").ask() or "1.1.1.1")
    try:
        with socket.create_connection((host, 443), timeout=5): print_success(f"{host}:443 reachable")
    except OSError as exc: print_error(f"Failed: {exc}")

def host_availability() -> None:
    raw = questionary.text("Enter authorized host:").ask()
    if not raw: return
    port = int(questionary.text("Port (default 443):").ask() or "443")
    try:
        with socket.create_connection((extract_hostname(raw), port), timeout=5): print_success(f"{raw}:{port} reachable")
    except OSError as exc: print_warning(f"Unreachable: {exc}")

def get_category() -> CategoryMenu:
    return CategoryMenu("Network", "Local IP, interfaces, connectivity, host check", [
        ToolItem("Local IP Information", "Show hostname and local IP", local_ip_info),
        ToolItem("Network Interfaces", "List IPv4/IPv6 interfaces", network_interfaces),
        ToolItem("Connectivity Checker", "Check outbound TCP/443", connectivity_checker),
        ToolItem("Authorized Host Check", "Check reachability of host:port", host_availability),
    ])
