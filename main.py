#!/usr/bin/env python3
"""Entry for the make.fun bounty 'What Your Phone Battery Really Thinks of You Wins'.

Writes one deadpan line, in the voice of a phone battery on its last 3%,
to entry.txt inside the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "3% left. You refreshed your ex's story 40 times today and called it "
    "'checking the time.' We're both dying; I'm just honest about it."
)

MAX_CHARS = 200
MAX_WORDS = 25


def check(text: str) -> tuple[int, int]:
    """Return (chars, words), raising if the line breaks the kit's gate."""
    chars, words = len(text), len(text.split())
    problems = [
        "not a single line" if text != text.strip() or "\n" in text else "",
        f"{chars} chars (limit {MAX_CHARS})" if not 1 <= chars <= MAX_CHARS else "",
        f"{words} words (limit {MAX_WORDS})" if words > MAX_WORDS else "",
        "blank" if not text.strip() else "",
    ]
    if any(problems):
        raise ValueError("invalid entry: " + "; ".join(p for p in problems if p))
    return chars, words


def main() -> None:
    check(ENTRY)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
