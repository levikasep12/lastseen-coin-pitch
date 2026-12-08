#!/usr/bin/env python3
"""One-line memecoin pitch.

Writes one straight-faced original pitch sentence to
/output/entry.txt for an invented memecoin that does not exist.
Standard library only, no network, no input files, deterministic:
every run writes the same bytes from any working directory.

The coin is $LASTSEEN, pegged to the exact minute an ex viewed a
story and chose silence, with supply burning on every read receipt.
No coin is bought, sold or promoted; the name is invented here.
"""

from pathlib import Path

# The pitch itself: invented name plus one straight-faced sentence.
LINE = (
    "$LASTSEEN is the first deflationary token pegged to the minute "
    "your ex viewed your story and chose silence, its supply burning "
    "on every read receipt."
)

# Output path fixed by the bounty spec (absolute, not relative to cwd).
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        raise ValueError("line must be one line of 1-200 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
