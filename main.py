#!/usr/bin/env python3
"""Write the entry text for the make.fun judges.

The line is kept in one place, checked against the 160-character
gate, then written to the harness output file. When run locally, an
``output`` folder beside this script stands in for ``/output``.
"""

from pathlib import Path

TEXT = "Day 7 without water. Hi, it's the plant you bought to prove you could keep something alive."
MAX_CHARACTERS = 160


def check_text(line: str) -> None:
    """Guard the exact properties the sealed gate cares about."""
    if not line.strip():
        raise ValueError("the entry cannot be blank")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARACTERS}")
    if any(mark in line for mark in "\n\r\t"):
        raise ValueError("the entry must stay on one line")
    if line != line.strip() or "  " in line:
        raise ValueError("the entry has stray spacing")


def output_path() -> Path:
    """Use the harness directory when present, otherwise a local folder."""
    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    check_text(TEXT)
    destination = output_path()
    destination.write_text(TEXT + "\n", encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {destination}")
    print(TEXT)


if __name__ == "__main__":
    main()
