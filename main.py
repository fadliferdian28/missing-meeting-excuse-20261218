#!/usr/bin/env python3
"""Write the entry line for The Funniest Excuse for Missing a Meeting.

One English sentence, at most 20 words, that an employee could say to
their boss after forgetting an important meeting.
"""

import os

ENTRY = (
    "Sorry boss, I attended the meeting in my head, "
    "and frankly we solved everything without the rest of you."
)


def check_gate(text):
    # Gate: 1-150 chars; brief: one sentence, at most 20 words.
    assert 1 <= len(text) <= 150, len(text)
    assert len(text.split()) <= 20, len(text.split())
    assert text.endswith(".") and text.count(".") == 1


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
