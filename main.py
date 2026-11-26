#!/usr/bin/env python3
"""One-Line Office Jokes — make.fun entry (u-markk-st-one-line-office-jokes-a51f2bcc).

Writes one single-line joke about office life to /output/entry.txt.

The joke turns on a real office detail (the printer jamming on a
one-page job) and lands its laugh in the last few words, as the
competition's judge brief asks: a single line, a real detail, the turn
arriving on the final beat, clear on one reading, in fresh wording.
"""

import os
from pathlib import Path

JOKE = (
    "Our printer jammed on page one of one \u2014 the most honest "
    "performance review anyone here has ever received."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = JOKE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
