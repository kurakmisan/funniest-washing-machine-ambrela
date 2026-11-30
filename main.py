#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say entry for @ambrela:
writes one fixed line, the funniest thing a washing machine would say,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR outside the grader).

The line is a single fixed string: deterministic, no network, no
randomness, no time. The output file holds the line plus one trailing
line end.
"""

import os
from pathlib import Path

LINE = (
    "I spin at 1,200 rpm and you still open the lid mid-cycle to add one "
    "sock. One. Sock."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    # Gate: 1-280 Unicode code points, at least one non-whitespace character.
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must contain a non-whitespace character"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    # Read back and verify the file holds exactly what was intended: a
    # silent encoding or write error must fail loudly instead of shipping
    # a different line to the judge.
    written = (output_dir / "entry.txt").read_text(encoding="utf-8")
    assert written == text, "entry.txt does not match the intended line"


if __name__ == "__main__":
    main()
