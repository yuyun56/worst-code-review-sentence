#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — entry for make.fun bounty
u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.

Writes one line (1-280 chars), the single most painful sentence you
could hear in a code review, to /output/entry.txt, with a local
fallback to output/entry.txt.
"""

import os

ENTRY = (
    "Looks good to me \u2014 I didn't actually read it, but the diff "
    "was so long I assumed someone else already checked the part "
    "that deletes production."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the competition gate: UTF-8 text, 1-280 chars,
    not only whitespace, and exactly one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(ENTRY)
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"


if __name__ == "__main__":
    main()
