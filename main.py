#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — one-liner entry.

The line: your phone knows everything — passcode, 3 a.m. searches,
47,000 undeleted photos — yet only gets charged at 1%. Its verdict:
it is not your phone, it is your hostage with a camera roll full of
evidence. One twist, one image, no self-counting.
"""

import hashlib
import os
import sys

LINE = (
    "I know your passcode, your 3 a.m. searches, and the 47,000 "
    "photos you'll never delete \u2014 yet you only charge me at 1%, "
    "so if I could talk I'd say: I'm not your phone, I'm your "
    "hostage with a camera roll full of evidence."
)

WORDS = 43
CHARS = 219


def word_count(text):
    return sum(1 for token in text.split() if token.strip("\u2014") != "")


def check_line(text):
    if word_count(text) != WORDS:
        raise ValueError(f"word count {word_count(text)} != {WORDS}")
    if len(text) != CHARS:
        raise ValueError(f"char count {len(text)} != {CHARS}")
    if "passcode" not in text or "hostage" not in text:
        raise ValueError("line lost its twist words")
    if text.count("I") < 2 or "evidence." not in text:
        raise ValueError("line lost its closing punch")
    return True


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        return os.path.join(out_dir, "entry.txt")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def store_line(text):
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    with open(path, encoding="utf-8") as fh:
        stored = fh.read()
    if stored != text + "\n":
        raise ValueError("read-back mismatch in entry.txt")
    return path


def main():
    check_line(LINE)
    print(LINE)
    stored = store_line(LINE)
    digest = hashlib.md5(LINE.encode("utf-8")).hexdigest()
    print(f"entry.txt written to {stored} ({len(LINE)} chars, md5 {digest})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
