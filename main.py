"""Confession of a toaster that cremated breakfast.

Emits the single excuse line the brief allows (English, first person,
no more than 160 characters) as entry.txt under the directory named
by MAKEFUN_OUTPUT_DIR, falling back to /output. Nothing beyond the
standard library is imported.
"""

import os
from pathlib import Path

CONFESSION = (
    "Your crumb tray held three raisins, a sesame seed, and my dignity, "
    "so I cremated the evidence before you could ask questions."
)
MAX_CHARS = 160


def check_line(line):
    if line != line.strip() or not line:
        raise ValueError("blank or padded line")
    if len(line.splitlines()) != 1:
        raise ValueError("more than one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"confession runs {len(line)} characters, cap is {MAX_CHARS}"
        )
    return line


def emit(line, folder):
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    destination = target / "entry.txt"
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def run():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    emit(check_line(CONFESSION), folder)


if __name__ == "__main__":
    run()
