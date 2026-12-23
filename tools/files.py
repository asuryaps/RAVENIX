from __future__ import annotations
import hashlib, mimetypes
from pathlib import Path
import questionary
from core.menu import CategoryMenu, ToolItem
from core.theme import print_error, print_info, print_success
from core.utils import resolve_safe_file

def _sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""): h.update(chunk)
    return h.hexdigest()

def file_metadata() -> None:
    raw = questionary.text("File path:").ask()
    if not raw: return
    p = resolve_safe_file(raw); s = p.stat()
    print_info(f"Path: {p} | Size: {s.st_size} bytes | Mode: {oct(s.st_mode & 0o777)}")

def detect_file_type() -> None:
    raw = questionary.text("File path:").ask()
    if not raw: return
    p = resolve_safe_file(raw)
    mime, _ = mimetypes.guess_type(p.name)
    print_success(f"MIME guess: {mime or 'unknown'}")

def verify_file_hash() -> None:
    raw = questionary.text("File path:").ask()
    exp = questionary.text("Expected SHA-256:").ask()
    if not raw or not exp: return
    actual = _sha256(resolve_safe_file(raw))
    if actual.lower() == exp.strip().lower(): print_success("VERIFIED: Hash matches.")
    else: print_error(f"MISMATCH: actual={actual}")

def get_category() -> CategoryMenu:
    return CategoryMenu("File Security", "Metadata, type detection, hash verify", [
        ToolItem("File Metadata", "Size and permissions", file_metadata),
        ToolItem("File Type Detection", "Detect MIME type", detect_file_type),
        ToolItem("Hash Verification", "Verify SHA-256 digest", verify_file_hash),
    ])
