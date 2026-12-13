#!/usr/bin/env python3
"""Being Human review entry for Akun 1.

Writes exactly one review line to /output/entry.txt.
The line is kept within 180 characters and 25 words.
"""

import os

# Two-star verdict: beautiful hardware, impractical daily upkeep.
REVIEW = (
    "Great graphics, terrible battery life: needs eight hours of sleep and "
    "three meals a day, and still walked into a room and forgot why ★★☆☆☆"
)


def main() -> None:
    """Validate the review limits, then write the entry file."""
    assert 1 <= len(REVIEW) <= 180, len(REVIEW)
    assert len(REVIEW.split()) <= 25, len(REVIEW.split())

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
