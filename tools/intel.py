from __future__ import annotations
import os
import questionary
import requests
from core.menu import CategoryMenu, ToolItem
from core.theme import print_info, print_warning

def _vt_headers() -> dict[str, str] | None:
    key = os.getenv("VT_API_KEY", "").strip()
    if not key:
        print_warning("VT_API_KEY not set. Export your VirusTotal API key.")
        return None
    return {"x-apikey": key}

def lookup_ip() -> None:
    h = _vt_headers()
    if not h: return
    ip = questionary.text("IP address:").ask()
    if not ip: return
    r = requests.get(f"https://www.virustotal.com/api/v3/ip_addresses/{ip.strip()}", headers=h, timeout=10)
    r.raise_for_status()
    print_info(str(r.json().get("data", {}).get("attributes", {}).get("last_analysis_stats", {})))

def lookup_domain() -> None:
    h = _vt_headers()
    if not h: return
    d = questionary.text("Domain:").ask()
    if not d: return
    r = requests.get(f"https://www.virustotal.com/api/v3/domains/{d.strip()}", headers=h, timeout=10)
    r.raise_for_status()
    print_info(str(r.json().get("data", {}).get("attributes", {}).get("last_analysis_stats", {})))

def lookup_hash() -> None:
    h = _vt_headers()
    if not h: return
    x = questionary.text("File hash:").ask()
    if not x: return
    r = requests.get(f"https://www.virustotal.com/api/v3/files/{x.strip()}", headers=h, timeout=10)
    r.raise_for_status()
    print_info(str(r.json().get("data", {}).get("attributes", {}).get("last_analysis_stats", {})))

def get_category() -> CategoryMenu:
    return CategoryMenu("Threat Intelligence", "Live VirusTotal lookups (VT_API_KEY)", [
        ToolItem("IP Reputation", "VT v3 IP lookup", lookup_ip),
        ToolItem("Domain Reputation", "VT v3 domain lookup", lookup_domain),
        ToolItem("Hash Intelligence", "VT v3 file hash lookup", lookup_hash),
    ])
