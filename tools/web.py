from __future__ import annotations
from urllib.parse import urljoin
import questionary
import requests
from rich.table import Table
from core.menu import CategoryMenu, ToolItem
from core.theme import console, print_error, print_info, print_success, print_warning
from core.utils import normalize_url

DEFAULT_TIMEOUT = 10
HEADERS = {"User-Agent": "RAVENIX-CLI/1.0"}
SEC_HEADERS = ["Strict-Transport-Security", "Content-Security-Policy", "X-Frame-Options", "X-Content-Type-Options", "Referrer-Policy", "Permissions-Policy"]

def _fetch(url: str) -> requests.Response:
    return requests.get(url, timeout=DEFAULT_TIMEOUT, headers=HEADERS, allow_redirects=True)

def analyze_headers() -> None:
    raw = questionary.text("Enter authorized URL:").ask()
    if not raw: return
    resp = _fetch(normalize_url(raw))
    t = Table(title=f"Security Headers: {resp.url}", border_style="grey37")
    t.add_column("Header", style="title"); t.add_column("Status", width=10); t.add_column("Value", style="muted")
    for h in SEC_HEADERS:
        v = resp.headers.get(h)
        t.add_row(h, "[success]PRESENT[/success]" if v else "[warning]MISSING[/warning]", v[:80] if v else "-")
    console.print(t)

def check_https() -> None:
    raw = questionary.text("Enter authorized domain or URL:").ask()
    if not raw: return
    url = normalize_url(raw)
    r = _fetch(url)
    print_success(f"HTTPS reachable: {r.url} (HTTP {r.status_code})")

def identify_technology() -> None:
    raw = questionary.text("Enter authorized URL:").ask()
    if not raw: return
    r = _fetch(normalize_url(raw))
    for h in ("Server", "X-Powered-By", "Via", "CF-RAY"):
        if h in r.headers: print_info(f"{h}: {r.headers[h]}")

def check_cookies() -> None:
    raw = questionary.text("Enter authorized URL:").ask()
    if not raw: return
    r = _fetch(normalize_url(raw))
    if not r.cookies: print_info("No cookies set."); return
    for c in r.cookies:
        print_info(f"{c.name} | Secure={c.secure} | HttpOnly={c.has_nonstandard_attr('HttpOnly')}")

def view_robots_txt() -> None:
    raw = questionary.text("Enter authorized URL:").ask()
    if not raw: return
    r = _fetch(urljoin(normalize_url(raw), "/robots.txt"))
    if r.status_code == 200: console.print(r.text[:3000])
    else: print_warning(f"HTTP {r.status_code}")

def check_security_txt() -> None:
    raw = questionary.text("Enter authorized URL:").ask()
    if not raw: return
    base = normalize_url(raw)
    for p in ("/.well-known/security.txt", "/security.txt"):
        r = _fetch(urljoin(base, p))
        if r.status_code == 200: console.print(r.text[:3000]); return
    print_error("security.txt not found.")

def get_category() -> CategoryMenu:
    return CategoryMenu("Web Security", "Headers, HTTPS, tech, cookies, robots.txt, security.txt", [
        ToolItem("HTTP Security Header Analyzer", "Check standard security headers", analyze_headers),
        ToolItem("HTTPS Checker", "Verify HTTPS availability", check_https),
        ToolItem("Technology Identification", "Inspect exposed server headers", identify_technology),
        ToolItem("Cookie Attribute Checker", "Audit Secure & HttpOnly flags", check_cookies),
        ToolItem("robots.txt Viewer", "Fetch robots.txt", view_robots_txt),
        ToolItem("security.txt Checker", "Check /.well-known/security.txt", check_security_txt),
    ])
