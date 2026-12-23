from __future__ import annotations
import csv, json
from datetime import datetime, timezone
from pathlib import Path
import questionary
from core.menu import CategoryMenu, ToolItem
from core.theme import print_error, print_success, print_warning

REPORTS_DIR = Path("reports")

def export_report(title: str, rows: list[dict[str, str]], fmt: str) -> Path:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(tz=timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    slug = "".join(c if c.isalnum() else "_" for c in title.lower()).strip("_") or "report"
    out_path = REPORTS_DIR / f"{slug}_{stamp}.{fmt}"
    if fmt == "json":
        out_path.write_text(json.dumps({"title": title, "generated_utc": stamp, "entries": rows}, indent=2), encoding="utf-8")
    elif fmt == "csv":
        keys = list(rows[0].keys()) if rows else ["item", "value"]
        with out_path.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(rows)
    elif fmt == "txt":
        lines = [f"RAVENIX REPORT: {title}", f"Generated: {stamp}", "-" * 40] + [" | ".join(f"{k}: {v}" for k, v in r.items()) for r in rows]
        out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    else:
        raise ValueError(f"Unsupported format: {fmt}")
    return out_path

def interactive_export() -> None:
    title = questionary.text("Report title:").ask()
    if not title: return
    fmt = questionary.select("Format:", choices=["txt", "json", "csv"]).ask()
    notes = questionary.text("Notes (semicolon-separated):").ask() or ""
    rows = [{"entry": x.strip()} for x in notes.split(";") if x.strip()]
    if not rows: print_warning("No entries."); return
    print_success(f"Saved to {export_report(title, rows, fmt)}")

def get_category() -> CategoryMenu:
    return CategoryMenu("Reports", "Export findings to TXT/JSON/CSV", [
        ToolItem("Export Findings Report", "Save notes to file", interactive_export),
    ])
