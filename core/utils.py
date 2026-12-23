"""Shared input validation, URL normalization, and safe I/O helpers."""
from __future__ import annotations
import ipaddress
from pathlib import Path
from urllib.parse import urlparse

def normalize_url(raw_url: str) -> str:
    url = raw_url.strip()
    if not url:
        raise ValueError("URL cannot be empty.")
    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"
    parsed = urlparse(url)
    if not parsed.netloc:
        raise ValueError(f"Invalid URL: {raw_url}")
    return url

def extract_hostname(target: str) -> str:
    cleaned = target.strip()
    if not cleaned:
        raise ValueError("Target cannot be empty.")
    if "://" in cleaned:
        parsed = urlparse(cleaned)
        if not parsed.hostname:
            raise ValueError(f"Could not extract hostname from: {target}")
        return parsed.hostname
    return cleaned.split("/")[0].split(":")[0]

def is_valid_ip(value: str) -> bool:
    try:
        ipaddress.ip_address(value.strip())
        return True
    except ValueError:
        return False

def resolve_safe_file(raw_path: str) -> Path:
    path = Path(raw_path.strip()).expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise IsADirectoryError(f"Path is not a regular file: {path}")
    return path
