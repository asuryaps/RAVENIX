from __future__ import annotations
import math, secrets, string
import questionary
from core.menu import CategoryMenu, ToolItem
from core.theme import console, print_info, print_success, print_warning

WORDLIST = ["anchor","beacon","cipher","cobalt","dagger","ember","falcon","flint","granite","harbor","iron","jasper","kernel","lantern","marble","nexus","obsidian","orbit","phantom","quartz","raven","shadow","signal","slate","spruce","summit","timber","vector","velvet","warden","zenith","zephyr"]

def _estimate_entropy(password: str) -> float:
    pool = 0
    if any(c.islower() for c in password): pool += 26
    if any(c.isupper() for c in password): pool += 26
    if any(c.isdigit() for c in password): pool += 10
    if any(c in string.punctuation for c in password): pool += len(string.punctuation)
    if any(c.isspace() for c in password): pool += 1
    return 0.0 if pool == 0 else len(password) * math.log2(pool)

def check_strength() -> None:
    pwd = questionary.password("Enter password:").ask()
    if not pwd: return
    entropy = _estimate_entropy(pwd)
    print_info(f"Length: {len(pwd)} | Entropy: {entropy:.2f} bits")

def generate_password() -> None:
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    print_success("".join(secrets.choice(alphabet) for _ in range(20)))

def generate_passphrase() -> None:
    print_success("-".join(secrets.choice(WORDLIST) for _ in range(5)))

def get_category() -> CategoryMenu:
    return CategoryMenu("Password Security", "Strength, entropy, generators", [
        ToolItem("Strength & Entropy", "Estimate entropy bits", check_strength),
        ToolItem("Random Password", "Generate CSPRNG password", generate_password),
        ToolItem("Passphrase Generator", "Generate word passphrase", generate_passphrase),
    ])
