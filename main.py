"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human problem
(the printer refusing to print black-and-white because it is out of cyan)
to /output/entry.txt, exactly as the competition's program/v1 harness asks.

The text is checked against the competition's own gate before it is
written: one sentence, at most 25 words, 1 to 180 characters, so a bad
draft can never be submitted by accident.
"""

import os

ENTRY = (
    "Error 0x0000007E: The printer is out of cyan, so your black-and-white "
    "document is now a hostage of the empty cyan cartridge."
)

MAX_WORDS = 25
MAX_CHARS = 180


def check_entry(text):
    """Refuse any text that would fail the competition's gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) != len(text):
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is over 180 characters")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry is over 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    check_entry(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
