#!/usr/bin/env python3
"""Write one one-star review, in the voice of a house cat, to /output/entry.txt.

The cat reviews its owner's work-from-home setup: the sunny chair stolen
for video calls, a tail typed on at the keyboard, an empty food bowl.
Sharp opening ("One star."), concrete office detail in every clause, and
the joke lands in the last three words. One line, 21 words, 108
characters, no trailing newline.
"""

import os
from pathlib import Path

REVIEW = "One star. He took my sunny chair for video calls, typed on my tail, left my bowl empty. Never purring again."


def main() -> None:
    # Gate rule: 1-130 UTF-8 characters, single line.
    if not 1 <= len(REVIEW) <= 130:
        raise ValueError("review must be 1-130 characters")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output = Path(out_dir) / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")
    if output.read_bytes() != REVIEW.encode("utf-8"):
        raise ValueError("written bytes differ from review")
    print(REVIEW)


if __name__ == "__main__":
    main()
