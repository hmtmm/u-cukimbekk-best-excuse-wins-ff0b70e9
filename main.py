"""Best Excuse Wins: write one excuse for missing a deadline.

The judge brief rewards a line that sounds like a real excuse said out
loud, with a specific detail and a sharp turn, kept tight. So the excuse
below is a small confession rather than a grand catastrophe: the work was
opened, the first sentence was read, and recovery took the day.
"""

import os
from pathlib import Path

MAX_CHARS = 140

# Revised after a first run: "two minutes early" makes the near-miss
# specific and sayable, "my own" sharpens the turn, and "all day" keeps
# the ending tight instead of trailing off.
EXCUSE = (
    "I missed the deadline because I opened the document two minutes early, "
    "read my own first sentence, and needed all day to recover."
)


def check(line: str) -> None:
    """Assert the gate limits and the one-line, one-sentence shape."""
    assert line.strip(), "entry must not be blank"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, max {MAX_CHARS}"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    terminators = sum(line.count(mark) for mark in ".!?")
    assert terminators == 1 and line.endswith("."), "entry must be a single sentence"


def main() -> None:
    check(EXCUSE)
    # The sandbox reads /output/entry.txt; ENTRY_OUTPUT only lets a local
    # test run write somewhere writable instead.
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")

    written = out.read_text(encoding="utf-8").rstrip("\n")
    assert written == EXCUSE, "read-back does not match the intended line"
    check(written)
    print(f"wrote {len(written)} chars to {out}: {written}")


if __name__ == "__main__":
    main()
