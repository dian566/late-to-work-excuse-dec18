#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun bounty."""

import os

ENTRY = (
    "LateAgain turns a goose holding your car hostage into a boss-ready "
    "excuse in one tap — sorry I'm late; download it before your boss asks why."
)


MAX_CHARS = 160  # the brief caps the excuse at 160 characters
REQUIRED_ANCHORS = ("sorry I'm late", "excuse", "goose")


def validate(entry: str) -> str:
    """Fail loudly if the entry breaks the brief, instead of submitting junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    lowered = entry.lower()
    missing = [a for a in REQUIRED_ANCHORS if a.lower() not in lowered]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
