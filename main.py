#!/usr/bin/env python3
"""The Excuse That Almost Works — make.fun entry.

Writes one line a gamer texts the boss to skip work on GTA 6 launch
week to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), validating
the competition gate (1-140 characters, at most 20 words, valid UTF-8,
not only whitespace, a single line) before writing.
"""

import os
import sys

ENTRY = (
    "sorry, locked out of the VPN at 7am, reset link went to my work "
    "email, which needs the VPN"
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"gate fail: entry is {len(text)} characters (limit 140)",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if len(text.split()) > 20:
        print(f"gate fail: entry is {len(text.split())} words (limit 20)",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate fail: entry must be a single line", file=sys.stderr)
        return 1
    if text != text.strip():
        print("gate fail: entry has leading or trailing whitespace",
              file=sys.stderr)
        return 1
    if "gta" in text.lower():
        # Naming the game outright is a confession, not an excuse:
        # a tired manager believes a boring IT loop, not a gamer
        # announcing launch week.
        print("gate fail: entry must not name the game", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
