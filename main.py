#!/usr/bin/env python3
"""The Moon Finally Answers Back -- make.fun entry.

A small program that writes one line, in the Moon's own voice,
answering everyone who has ever stared up at it, wished on it,
howled at it, or made it a late-night promise.

No network, no dependencies, no system paths read. It writes the
entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt),
with no trailing newline.
"""

import os

ENTRY = "I've heard every wish, every howl, every 2 a.m. promise for four billion years \u2014 and not once has anyone asked how I'm doing. I'm fine. Tired, but fine."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def verify():
    """Read the entry back and check the gate: 1-240 chars, one line.

    Checks the text and the raw bytes: the file must decode as UTF-8,
    hold a single line, and end without a trailing newline.
    """
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "rb") as f:
        raw = f.read()
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"
    text = raw.decode("utf-8")
    assert raw == text.encode("utf-8"), "entry.txt is not clean UTF-8"
    assert 1 <= len(text) <= 240, "length %d out of range" % len(text)
    assert text.strip(), "entry is only whitespace"
    assert len(text.splitlines()) == 1, "entry must be a single line"
    assert text == ENTRY, "entry.txt does not match the Moon's line"
    return len(text)


def main():
    write_entry()
    n = verify()
    print("entry written: %d characters" % n)


if __name__ == "__main__":
    main()
