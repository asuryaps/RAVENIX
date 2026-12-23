from __future__ import annotations
import questionary
import requests
from rich.table import Table
from core.menu import CategoryMenu, ToolItem
from core.theme import console, print_warning

def search_cve() -> None:
    kw = questionary.text("CVE ID or keyword:").ask()
    if not kw: return
    kw = kw.strip()
    params = {"cveId": kw} if kw.upper().startswith("CVE-") else {"keywordSearch": kw, "resultsPerPage": 5}
    r = requests.get("https://services.nvd.nist.gov/rest/json/cves/2.0", params=params, timeout=12)
    r.raise_for_status()
    vulns = r.json().get("vulnerabilities", [])
    if not vulns: print_warning("No CVEs found."); return
    t = Table(title="NVD CVE Results", border_style="grey37")
    t.add_column("CVE ID", style="brand"); t.add_column("Summary")
    for v in vulns:
        cve = v.get("cve", {})
        desc = next((d["value"] for d in cve.get("descriptions", []) if d["lang"] == "en"), "")
        t.add_row(cve.get("id", "-"), desc[:90])
    console.print(t)

def get_category() -> CategoryMenu:
    return CategoryMenu("CVE", "Live NVD 2.0 CVE search", [
        ToolItem("CVE Search", "Look up CVE IDs via NVD API", search_cve),
    ])
