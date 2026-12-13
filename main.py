#!/usr/bin/env python3
"""Being-human one-line review entry: writes one line to /output/entry.txt."""
import os

LINE = (
    "Great graphics, terrible battery life: needs eight hours of sleep and "
    "three meals a day, and still walked into a room and forgot why ★★☆☆☆"
)

assert 1 <= len(LINE) <= 180, len(LINE)
assert len(LINE.split()) <= 25, len(LINE.split())
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
