#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio.

Writes one line to /output/entry.txt: the dating-app bio a robot
vacuum cleaner would post about itself. The bio is built from the
machine's own life -- charging, an empty dustbin, and the couch it
keeps getting kicked under -- in a self-deprecating homebody voice
a person would actually swipe on. One fixed string, so every run
writes byte-identical output.
"""

import os

BIO = (
    "Homebody. My idea of a wild night is a full charge and an empty "
    "dustbin. Seeking someone who won't kick me under the couch."
)


def main() -> None:
    text = BIO.strip()
    assert 1 <= len(text) <= 160, "gate: entry must be 1-160 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
