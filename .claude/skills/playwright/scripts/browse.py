#!/usr/bin/env python3
"""Браузер агента: открыть URL, прочитать текст, снять скриншот.

Использование:
    python3 browse.py <URL> [--screenshot out.png] [--text]

Запускать из venv скилла (создаётся через setup.sh):
    ~/.claude/skills/playwright/scripts/.venv/bin/python browse.py ...
Обёртка ниже сама подхватывает venv, если скрипт зовут через системный python3.
"""
import argparse
import os
import sys

# Если нас позвали НЕ из venv скилла — перезапуститься его интерпретатором.
_HERE = os.path.dirname(os.path.abspath(__file__))
_VENV_PY = os.path.join(_HERE, ".venv", "bin", "python")
if os.path.exists(_VENV_PY) and os.path.realpath(sys.executable) != os.path.realpath(_VENV_PY):
    os.execv(_VENV_PY, [_VENV_PY, os.path.abspath(__file__), *sys.argv[1:]])

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("❌ Playwright не установлен. Запусти: bash "
             + os.path.join(_HERE, "setup.sh"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Браузер агента (Playwright)")
    ap.add_argument("url")
    ap.add_argument("--screenshot", metavar="FILE", help="сохранить скриншот в PNG")
    ap.add_argument("--text", action="store_true", help="вывести видимый текст страницы")
    ap.add_argument("--timeout", type=int, default=30000, help="таймаут, мс")
    args = ap.parse_args()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        try:
            page.goto(args.url, wait_until="networkidle", timeout=args.timeout)
        except Exception as e:  # noqa: BLE001
            print(f"⚠️  не удалось загрузить {args.url}: {e}", file=sys.stderr)
            browser.close()
            return 2
        print(f"title: {page.title()}")
        if args.screenshot:
            page.screenshot(path=args.screenshot, full_page=True)
            print(f"screenshot: {args.screenshot}")
        if args.text:
            print("---")
            print(page.inner_text("body"))
        browser.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
