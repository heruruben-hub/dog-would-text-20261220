#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You — make.fun entry.

Writes one dog-voice text message (1-160 characters) to /output/entry.txt,
falling back to out/entry.txt when /output is not writable.
"""

import os

ENTRY = (
    "update: i defended the house from the mailman, ate ur slipper "
    "(it started it), and hired the cat as my lawyer. bring cheese "
    "or see u in bark court"
)


def _write_entry(path: str) -> None:
    """Write ENTRY to ``path``, creating its parent directory first."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    try:
        _write_entry("/output/entry.txt")
    except OSError:
        _write_entry(os.path.join("out", "entry.txt"))
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
