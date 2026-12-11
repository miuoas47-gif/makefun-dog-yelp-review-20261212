#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single line to entry.txt: a Yelp-style review written from
the dog's point of view.

The line opens with a star rating -- four stars out of five, which is
the joke's engine: praise with one star docked for a grievance -- and
then packs in specific, concrete, funny household details that only a
dog would complain about. The treats earn five stars, but the vacuum
cleaner eats the dog's naps, the human spells out W-A-L-K like it is a
password, and bath day is a betrayal the dog will never forget. It
closes on a warm note ("Would still move in again"), the grudging
recommendation that makes it sound like a real Yelp review rather than
a complaint. One line, 173 characters, well under the 199-character
limit, with a single trailing newline.
"""

import os

MAX_CHARS = 199

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 \u2014 The treats are five stars, but the "
    "vacuum eats my naps, he spells W-A-L-K like a password, and bath "
    "day is a betrayal I will never forget. Would still move in again."
)


def main():
    # Enforce the spec in code, not just by trusting the literal: one
    # line only, no embedded newline, within the character limit.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("review line must be a single line")
    if len(LINE) > MAX_CHARS:
        raise ValueError("review line exceeds %d characters" % MAX_CHARS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    os.chmod(out_dir, 0o755)


if __name__ == "__main__":
    main()
