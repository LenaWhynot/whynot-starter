#!/usr/bin/env bash
# Один раз: создаёт venv внутри папки скилла и ставит Playwright + Chromium.
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV="$SKILL_DIR/.venv"

if ! command -v python3 >/dev/null 2>&1; then
  echo "❌ Нужен Python 3. macOS: brew install python. Потом запусти setup.sh снова." >&2
  exit 1
fi

if [ ! -d "$VENV" ]; then
  echo "→ создаю окружение в $VENV"
  python3 -m venv "$VENV"
fi

# shellcheck disable=SC1091
source "$VENV/bin/activate"
python -m pip install --quiet --upgrade pip
python -m pip install --quiet playwright
echo "→ ставлю браузер Chromium (может занять минуту)"
python -m playwright install chromium

echo "✅ Готово. Дальше можно вызывать browse.py и render.py."
