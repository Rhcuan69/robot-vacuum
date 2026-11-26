#!/usr/bin/env python3
"""Robot vacuum's excuse for missing a spot.

Writes one original one-line excuse to $OUTPUT_DIR/entry.txt
(default /output when OUTPUT_DIR is unset).

Pure standard library, no network, no randomness: every run writes
the same bytes, so two runs are byte-identical.
"""

import os

LINE = (
    "I didn't miss that spot \u2014 the dust bunny unionised, "
    "and I don't cross picket lines on 12% battery."
)


def _check(line):
    """Fail loudly if the line ever stops meeting the gate (1-120 chars,
    single line, not only whitespace) instead of writing a bad entry."""
    assert 1 <= len(line) <= 120, "entry must be 1-120 characters"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"


def main():
    _check(LINE)
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
