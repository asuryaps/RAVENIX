#!/usr/bin/env python3
"""RAVENIX - Universal Cybersecurity CLI Toolkit launcher."""

from __future__ import annotations

import sys

from core.menu import CategoryMenu, run_main_menu
from core.theme import console
from tools import (
    cve,
    dns,
    files,
    hashes,
    logs,
    network,
    passwords,
    privacy,
    reports,
    ssl,
    system,
    intel,
    utilities,
    web,
)


def build_categories() -> list[CategoryMenu]:
    """Register all active RAVENIX tool categories."""
    return [
        web.get_category(),
        network.get_category(),
        dns.get_category(),
        files.get_category(),
        hashes.get_category(),
        passwords.get_category(),
        system.get_category(),
        intel.get_category(),
        cve.get_category(),
        ssl.get_category(),
        logs.get_category(),
        privacy.get_category(),
        reports.get_category(),
        utilities.get_category(),
    ]


def main() -> int:
    try:
        run_main_menu(build_categories())
        return 0
    except KeyboardInterrupt:
        console.print("\n[warning]Interrupted by user. Exiting safely.[/warning]")
        return 130


if __name__ == "__main__":
    sys.exit(main())
