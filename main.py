#!/usr/bin/env python3
# One excuse for the missed 9 AM call: a toddler, a Leave button,
# and a parent who attended the meeting in forty-second shifts.

import os as _os
import sys as _sys

_PARTS = [
    "Sorry I missed the 9 AM call — my toddler kept tapping Leave, ",
    "so I caught it in forty-second shifts.",
]
ENTRY = "".join(_PARTS)
LIMIT = 120


def _destination():
    folder = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return _os.path.join(folder, "entry.txt")


def _check(text):
    assert text.strip(), "blank entry"
    assert "\n" not in text and "\r" not in text, "must stay one line"
    assert 1 <= len(text) <= LIMIT, "outside the character limit"


def run():
    _check(ENTRY)
    target = _destination()
    _os.makedirs(_os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(target, "r", encoding="utf-8") as fh:
        assert fh.read() == ENTRY + "\n", "written text changed"
    print(ENTRY)
    return 0


if __name__ == "__main__":
    _sys.exit(run())
