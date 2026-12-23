from __future__ import annotations
import hashlib
import questionary
from rich.table import Table
from core.menu import CategoryMenu, ToolItem
from core.theme import console, print_error, print_success
from core.utils import resolve_safe_file

ALGOS = ("sha256", "sha512", "sha1", "md5")

def compute_text_hashes() -> None:
    text = questionary.text("Enter text:").ask()
    if text is None: return
    t = Table(title="Text Hashes", border_style="grey37")
    t.add_column("Algo", style="brand"); t.add_column("Digest")
    for a in ALGOS: t.add_row(a.upper(), hashlib.new(a, text.encode()).hexdigest())
    console.print(t)

def hash_file() -> None:
    raw = questionary.text("File path:").ask()
    if not raw: return
    p = resolve_safe_file(raw)
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""): h.update(chunk)
    print_success(f"SHA-256: {h.hexdigest()}")

def compare_hashes() -> None:
    h1 = questionary.text("First hash:").ask()
    h2 = questionary.text("Second hash:").ask()
    if not h1 or not h2: return
    if h1.strip().lower() == h2.strip().lower(): print_success("MATCH")
    else: print_error("MISMATCH")

def get_category() -> CategoryMenu:
    return CategoryMenu("Hash Lab", "SHA-256, SHA-512, SHA-1, MD5, file hash", [
        ToolItem("Text Hash Generator", "Compute SHA-256/512/1 & MD5", compute_text_hashes),
        ToolItem("File Hashing", "SHA-256 file hash", hash_file),
        ToolItem("Hash Comparison", "Compare two digests", compare_hashes),
    ])
