"""Offline unit tests for RAVENIX core helpers and modules."""
from __future__ import annotations
import hashlib
from pathlib import Path
from core.utils import extract_hostname, is_valid_ip, normalize_url
from tools.passwords import _estimate_entropy
from tools.reports import export_report

def test_normalize_url() -> None:
    assert normalize_url("example.com") == "https://example.com"
    assert normalize_url("http://example.com/a") == "http://example.com/a"

def test_extract_hostname() -> None:
    assert extract_hostname("https://example.com:8443/path") == "example.com"
    assert extract_hostname("example.org/test") == "example.org"

def test_is_valid_ip() -> None:
    assert is_valid_ip("192.168.1.1") is True
    assert is_valid_ip("::1") is True
    assert is_valid_ip("999.999.999.999") is False

def test_entropy_estimation() -> None:
    assert _estimate_entropy("R@v3n!x_S3cur3#2026") > _estimate_entropy("123456")

def test_sha256_file_digest(tmp_path: Path) -> None:
    sample = tmp_path / "sample.txt"
    sample.write_text("ravenix", encoding="utf-8")
    assert hashlib.sha256(sample.read_bytes()).hexdigest() == hashlib.sha256(b"ravenix").hexdigest()

def test_export_report_json_and_csv(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr("tools.reports.REPORTS_DIR", tmp_path)
    rows = [{"check": "HSTS", "status": "PRESENT"}]
    assert export_report("Demo", rows, "json").is_file()
    assert export_report("Demo", rows, "csv").is_file()
    assert export_report("Demo", rows, "txt").is_file()

