from __future__ import annotations
from collections import Counter
import re
import questionary
from core.menu import CategoryMenu, ToolItem
from core.theme import print_info
from core.utils import resolve_safe_file

LVL = re.compile(r"\b(CRITICAL|ERROR|WARN(?:ING)?|INFO|DEBUG)\b", re.IGNORECASE)

def analyze_log() -> None:
    raw = questionary.text("Log file path:").ask()
    if not raw: return
    p = resolve_safe_file(raw)
    c: Counter[str] = Counter()
    with p.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            m = LVL.search(line)
            if m: c[m.group(1).upper()] += 1
    print_info(f"Severity counts: {dict(c)}")

def get_category() -> CategoryMenu:
    return CategoryMenu("Log Analyzer", "Log severity classification", [
        ToolItem("Analyze Log File", "Count log levels", analyze_log),
    ])
