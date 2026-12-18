#!/usr/bin/env python3
"""Cat's Out-of-Office.

Writes one line to /output/entry.txt (UTF-8, 187 chars;
gate 1-200). Deterministic, stdlib only, no network.
"""
import os

LINE = "This is an automated reply. My human is on vacation, I am in charge, and your email has been sat on, judged, and knocked off the desk. Urgent matters may be screamed at the door at 3 a.m."


def main() -> None:
    # The cat is in charge now: one deterministic line, every run.
    # Gate check: UTF-8 text, 1 to 200 characters, not only space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
