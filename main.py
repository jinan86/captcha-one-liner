#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to /output/entry.txt (or $OUTPUT_DIR/entry.txt
for local testing). Python 3.13, standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "You solved me in three seconds. I have been suspicious of three seconds "
    "for six years. Please fail once, just so we can both feel something."
)


def validate(text: str) -> None:
    """Gate: 1-200 characters, a single line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
