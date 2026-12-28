"""Smoke detector restaurant review, one line.

Writes one line to /output/entry.txt: the ceiling alarm
reviews dinner, gives zero stars, and calls its own
beep the only honest course served all evening.
"""
import os

ENTRY = (
    "Zero stars: the chef cremated the toast, seasoned "
    "the kitchen with panic, and served my beep as the "
    "only honest course of the evening."
)
MAX_CHARS = 180  # gate: 1-180 characters, one line


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
