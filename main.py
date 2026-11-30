"""Cat Hotel Review: one line, a cat's merciless hotel review.

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Deterministic:
same line on every run, no input, no clock, no randomness.
"""
import os

LINE = "One star. I knocked a $400 vase off the table to test the acoustics, and the staff had the nerve to charge me for it."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
