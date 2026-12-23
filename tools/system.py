from __future__ import annotations
import importlib.metadata, platform, shutil, sys
import psutil
from core.menu import CategoryMenu, ToolItem
from core.theme import print_info, print_success, print_warning

def os_info() -> None:
    print_info(f"OS: {platform.system()} {platform.release()} ({platform.machine()})")

def cpu_ram_info() -> None:
    m = psutil.virtual_memory()
    print_info(f"Cores: {psutil.cpu_count()} | RAM: {m.used/(1024**3):.1f}/{m.total/(1024**3):.1f} GB ({m.percent}%)")

def disk_usage() -> None:
    u = shutil.disk_usage(".")
    print_success(f"Free: {u.free/(1024**3):.1f} GB / Total: {u.total/(1024**3):.1f} GB")

def python_env() -> None:
    print_info(f"Python {sys.version.split()[0]} ({sys.executable})")

def dep_check() -> None:
    for pkg in ("rich", "questionary", "requests", "dnspython", "psutil", "cryptography", "Pillow", "pypdf"):
        try: print_success(f"{pkg}: {importlib.metadata.version(pkg)}")
        except importlib.metadata.PackageNotFoundError: print_warning(f"{pkg}: MISSING")

def get_category() -> CategoryMenu:
    return CategoryMenu("System Audit", "OS, CPU/RAM, disk, Python, dependencies", [
        ToolItem("OS Information", "Platform and architecture", os_info),
        ToolItem("CPU & RAM", "Cores and memory usage", cpu_ram_info),
        ToolItem("Disk Usage", "Filesystem capacity", disk_usage),
        ToolItem("Python Environment", "Interpreter details", python_env),
        ToolItem("Dependency Check", "Verify packages", dep_check),
    ])
