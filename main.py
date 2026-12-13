#!/usr/bin/env python3
"""Funniest excuse for being late, in one line.

Gate: /output/entry.txt is UTF-8 text of 1-200 characters.
Judge brief: one funny excuse, specific and absurd over generic,
deadpan, short; no paragraphs, explanations, or lists.

Angles weighed before settling:
- an alarm clock that snoozed its owner (neat reversal, a bit familiar)
- a cat sitting on the keys demanding rent (visual, but cats blocking
  doors is well-worn territory)
- a toddler taking the keys hostage for a cookie (a tiny criminal,
  a clear ransom, and a negotiation nobody wins quickly)
The toddler wins: it is a whole scene in one breath, the demand is
small enough to be believable and petty enough to be funny, and
"ransom" lands the deadpan without needing a second sentence.
"""

import os
import sys

LINE = "Sorry I'm late: my toddler hid my keys and demanded a cookie as ransom."


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence ending in '.'")
    if len(text.split()) > 20:
        raise ValueError("keep it short: at most 20 words")
    text.encode("utf-8")  # raises if not encodable


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != LINE:
        raise ValueError("written entry does not match the line")
    print(f"{len(LINE)} chars, {len(LINE.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
