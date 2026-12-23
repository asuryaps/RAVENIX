from __future__ import annotations
import socket, ssl
from datetime import datetime, timezone
from cryptography import x509
import questionary
from core.menu import CategoryMenu, ToolItem
from core.theme import print_error, print_info, print_success
from core.utils import extract_hostname

def inspect_ssl() -> None:
    raw = questionary.text("Domain or URL:").ask()
    if not raw: return
    host = extract_hostname(raw)
    ctx = ssl.create_default_context()
    try:
        with socket.create_connection((host, 443), timeout=7) as s:
            with ctx.wrap_socket(s, server_hostname=host) as tls:
                cert = x509.load_der_x509_certificate(tls.getpeercert(binary_form=True))
                days = (cert.not_valid_after_utc - datetime.now(tz=timezone.utc)).days
                print_success(f"{host} | TLS: {tls.version()} | Days left: {days}")
                print_info(f"Issuer: {cert.issuer.rfc4514_string()}")
    except Exception as exc:
        print_error(f"SSL error: {exc}")

def get_category() -> CategoryMenu:
    return CategoryMenu("SSL / TLS", "Certificate expiry, issuer, TLS version", [
        ToolItem("Inspect SSL/TLS Certificate", "Validate cert and expiry", inspect_ssl),
    ])
