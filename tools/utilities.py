from __future__ import annotations
import base64, ipaddress, json
from datetime import datetime, timezone
from urllib.parse import urlparse
import questionary
from core.menu import CategoryMenu, ToolItem
from core.theme import console, print_error, print_info, print_success

def validate_ip() -> None:
    raw = questionary.text("IP address:").ask()
    if not raw: return
    try:
        a = ipaddress.ip_address(raw.strip())
        print_success(f"Valid IPv{a.version}: {a} (private={a.is_private})")
    except ValueError: print_error("Invalid IP")

def cidr_calculator() -> None:
    raw = questionary.text("CIDR (e.g. 192.168.1.0/24):").ask()
    if not raw: return
    try:
        n = ipaddress.ip_network(raw.strip(), strict=False)
        print_info(f"Network: {n.network_address} | Broadcast: {n.broadcast_address} | Count: {n.num_addresses}")
    except ValueError as exc: print_error(str(exc))

def parse_url() -> None:
    raw = questionary.text("URL:").ask()
    if not raw: return
    p = urlparse(raw.strip())
    print_info(f"scheme={p.scheme} netloc={p.netloc} path={p.path} query={p.query}")

def base64_tool() -> None:
    act = questionary.select("Action:", choices=["Encode", "Decode"]).ask()
    txt = questionary.text("Text:").ask()
    if not act or txt is None: return
    try:
        out = base64.b64encode(txt.encode()).decode() if act == "Encode" else base64.b64decode(txt.encode()).decode()
        print_success(out)
    except Exception as exc: print_error(str(exc))

def json_formatter() -> None:
    raw = questionary.text("Raw JSON:").ask()
    if not raw: return
    try: console.print_json(json.dumps(json.loads(raw), indent=2))
    except json.JSONDecodeError as exc: print_error(str(exc))

def timestamp_converter() -> None:
    raw = questionary.text("Unix timestamp (blank for now):").ask()
    ts = float(raw) if raw and raw.strip() else datetime.now(tz=timezone.utc).timestamp()
    print_success(datetime.fromtimestamp(ts, tz=timezone.utc).isoformat())

def get_category() -> CategoryMenu:
    return CategoryMenu("Utilities", "IP, CIDR, URL, Base64, JSON, timestamps", [
        ToolItem("IP Validation", "Validate IPv4/IPv6", validate_ip),
        ToolItem("CIDR Calculator", "Subnet summary", cidr_calculator),
        ToolItem("URL Parser", "Break down URL", parse_url),
        ToolItem("Base64 Encode/Decode", "Convert Base64", base64_tool),
        ToolItem("JSON Formatter", "Pretty-print JSON", json_formatter),
        ToolItem("Timestamp Converter", "Unix to UTC ISO-8601", timestamp_converter),
    ])
