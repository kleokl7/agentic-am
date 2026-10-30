#!/bin/bash
# Read-only Telegram sweep (see telegram_read.py) — OPTIONAL module.
# TELEGRAM_PYTHON: a Python with Telethon installed (e.g. ~/.venvs/telegram/bin/python);
# without it the system python3 runs and telegram_read.py exits "NOT CONFIGURED".
# TELEGRAM_SESSION_DIR: the folder with your Telethon session and its .env.
PY="${TELEGRAM_PYTHON:-python3}"
exec "$PY" "$(cd "$(dirname "$0")" && pwd)/telegram_read.py" "$@"
