#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — entry program.

Writes the single call to /output/entry.txt.
Gate: UTF-8 text, 1-160 characters, not only whitespace.
Spot was near $47,770 on 2026-12-13, up about 11% on the week, with
ETF inflows ending a six-week outflow streak and futures net short.
"""
import os

LINE = (
    "$51,250 by next Friday: ETF inflows just ended a six-week outflow "
    "streak while futures stay net short, so a squeeze through $50,000 "
    "has fuel."
)


def main():
    # Keep the output readable by the grader user, whatever the umask
    # of the sandbox process that launches this entry.
    os.umask(0o022)
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
