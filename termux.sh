#!/usr/bin/env bash
set -euo pipefail
pkg update -y && pkg install -y python libffi openssl
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo "Termux setup complete. Run: python ravenix.py"
