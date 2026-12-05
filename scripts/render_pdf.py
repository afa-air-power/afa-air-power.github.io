#!/usr/bin/env python3
"""Рендер HTML-страниц сайта в PDF через headless Chromium.

По умолчанию собирает резюме. Цели можно добавлять в TARGETS — скрипт
подходит и для других печатных документов (портфолио, одностраничники).
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TARGETS = {
    "resume": ("resume.html", "assets/files/Andrey-Firstov-Resume.pdf"),
    # "portfolio": ("portfolio.html", "assets/files/Andrey-Firstov-Portfolio.pdf"),
}


def find_browser() -> str:
    candidates = [
        os.environ.get("CHROME_PATH"),
        os.environ.get("CHROME_BIN"),
        "chromium",
        "chromium-browser",
        "google-chrome",
        "google-chrome-stable",
        "chrome",
    ]
    for candidate in candidates:
        if not candidate:
            continue
        path = shutil.which(candidate) if not Path(candidate).is_file() else candidate
        if path:
            return path
    raise SystemExit(
        "Не найден Chromium/Chrome. Укажите путь через CHROME_PATH "
        "или установите chromium."
    )


def render(browser: str, name: str) -> None:
    source, output = TARGETS[name]
    source_path = ROOT / source
    output_path = ROOT / output

    if not source_path.exists():
        raise SystemExit(f"Нет исходной страницы: {source_path}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    url = source_path.as_uri()

    with tempfile.TemporaryDirectory(prefix="render-pdf-") as profile:
        command = [
            browser,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--hide-scrollbars",
            "--run-all-compositor-stages-before-draw",
            "--no-pdf-header-footer",
            "--virtual-time-budget=5000",
            f"--user-data-dir={profile}",
            f"--print-to-pdf={output_path}",
            url,
        ]
        print(f"→ {name}: {source} → {output}")
        subprocess.run(command, cwd=ROOT, check=True)

    if not output_path.exists() or output_path.stat().st_size == 0:
        raise SystemExit(f"PDF не создан: {output_path}")

    size_kb = output_path.stat().st_size / 1024
    print(f"  готово: {output_path.relative_to(ROOT)} ({size_kb:.1f} КБ)")


def main() -> None:
    requested = sys.argv[1:] or ["all"]
    if "all" in requested:
        names = list(TARGETS)
    else:
        names = requested

    unknown = [name for name in names if name not in TARGETS]
    if unknown:
        raise SystemExit(
            f"Неизвестные цели: {', '.join(unknown)}. "
            f"Доступно: {', '.join(TARGETS)} или all."
        )

    browser = find_browser()
    for name in names:
        render(browser, name)


if __name__ == "__main__":
    main()
