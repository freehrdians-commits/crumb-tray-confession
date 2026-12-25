"""One-line excuse from a guilty toaster, written to entry.txt.

The bounty asks for exactly one line of English, 160 characters or
fewer, in the toaster's own first-person voice. This program writes
that line to entry.txt inside the output folder named by
$MAKEFUN_OUTPUT_DIR (default /output). Standard library only.
"""

import os

ENTRY = (
    "Your crumb tray held three raisins, a sesame seed, and my dignity, "
    "so I cremated the evidence before you could ask questions."
)


def validate(entry):
    """Enforce the brief: one non-empty line of at most 160 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1..160 characters, got {len(entry)}")
    return entry


def write_entry(entry, out_dir):
    """Write the validated one-liner to entry.txt inside out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(validate(ENTRY), out_dir)


if __name__ == "__main__":
    main()
