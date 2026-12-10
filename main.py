#!/usr/bin/env python3
"""Write one original printer excuse to the required output file."""

from pathlib import Path

# The test page works; the page that matters gets ghosted.
EXCUSE = (
    "It printed a flawless test page, proved it was alive, "
    "then ghosted my deadline like we never worked together."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
