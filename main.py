#!/usr/bin/env python3
"""Entry for make.fun's Funniest Error Message bounty.

Writes one sentence, at most 25 words, to /output/entry.txt:
an error message for an everyday human problem, complete with
a realistic error code.
"""
import os

LINE = "Error 0x80004005: Unspecified error — your socks are wet and nobody knows why."

# The gate the judge applies: UTF-8 text of 1 to 180 characters, not
# only white space. The task adds: one sentence, at most 25 words.
# Check our own output first so a bad edit fails loudly here
# instead of silently at grading.
TEXT = LINE.strip()
assert 1 <= len(TEXT) <= 180, f"entry must be 1-180 characters, got {len(TEXT)}"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "entry must be one sentence"
assert len(TEXT.split()) <= 25, f"entry must be at most 25 words, got {len(TEXT.split())}"
TEXT.encode("utf-8")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
