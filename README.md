# RAVENIX

Universal, read-only **Python CLI cybersecurity toolkit** designed to run directly inside your terminal—no browser, GUI, desktop app, or web server required.

## Supported Operating Systems

- **Kali Linux**
- **Ubuntu / Debian**
- **Fedora**
- **macOS** (Apple Silicon & Intel)
- **Windows 10 / 11**
- **Android** (Termux)

**Requirement:** Python 3.10+ (normal usage does not require root/admin access).

---

## Setup & Installation by OS

### Kali Linux / Ubuntu / Debian
```bash
sudo apt update && sudo apt install -y git python3 python3-pip python3-venv
git clone https://github.com/asuryaps/RAVENIX
cd RAVENIX
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python ravenix.py
```

### Fedora
```bash
sudo dnf install -y git python3 python3-pip
git clone https://github.com/asuryaps/RAVENIX
cd RAVENIX
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python ravenix.py
```

### macOS (Apple Silicon & Intel)
```bash
brew install git python3
git clone https://github.com/asuryaps/RAVENIX
cd RAVENIX
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python ravenix.py
```

### Windows 10 / 11 (PowerShell / CMD)
```powershell
git clone https://github.com/asuryaps/RAVENIX
cd RAVENIX
py -3 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python ravenix.py
```

### Android (Termux)
```bash
pkg update -y && pkg upgrade -y
pkg install -y git python libffi openssl
git clone https://github.com/asuryaps/RAVENIX
cd RAVENIX
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python ravenix.py
```

---

## Optional Live APIs

- **Threat Intelligence** lookups require your own `VT_API_KEY` environment variable.
- **CVE** lookups query the public NVD 2.0 API.

## Testing

```bash
pytest -v
```

## Authorized Use Only

Use RAVENIX solely on systems, networks, and domains you own or have explicit written permission to assess.
