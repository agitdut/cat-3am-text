#!/usr/bin/env python3
"""Write one deterministic 3 A.M. cat text to the output path.

The joke stacks three very cat emergencies: a haunted hallway at
3:04 AM, a bowl that is only 94% full (therefore empty), and the
human's face promoted to emergency button. The line is fixed, so
every run produces byte-identical output. No randomness, no
network, no input.
"""
import os

LINE = (
    "3:04 AM: the hallway is haunted, my bowl is 94% full, "
    "and I have chosen your face as the emergency button."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-empty line"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
