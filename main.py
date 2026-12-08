#!/usr/bin/env python3
"""Write the funniest captcha one-liner entry to /output/entry.txt."""

import os

ENTRY_TEXT = "You solved me in three seconds. I have been suspicious of three seconds for six years. Please fail once, just so we can both feel something."


def validate(text: str) -> None:
    """Check the entry text meets the competition constraints."""
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
