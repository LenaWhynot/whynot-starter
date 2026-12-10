#!/usr/bin/env python3
"""Рендер локального HTML в PNG заданного размера (по умолчанию 1080×1350).

Использование:
    python3 render.py <input.html> <output.png> [--width 1080] [--height 1350]
"""
import argparse
import os
import sys
from urllib.parse import quote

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
    ap = argparse.ArgumentParser(description="HTML → PNG (Playwright)")
    ap.add_argument("input_html")
    ap.add_argument("output_png")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1350)
    args = ap.parse_args()

    if not os.path.exists(args.input_html):
        sys.exit(f"❌ нет файла: {args.input_html}")

    url = "file://" + quote(os.path.abspath(args.input_html), safe="/")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": args.width, "height": args.height},
            device_scale_factor=2,  # ретина: чёткость 2×
        )
        page.goto(url, wait_until="networkidle")
        page.screenshot(path=args.output_png, clip={
            "x": 0, "y": 0, "width": args.width, "height": args.height,
        })
        browser.close()
    print(f"✅ {args.output_png} ({args.width}×{args.height}, 2×)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
