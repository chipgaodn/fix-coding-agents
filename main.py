#!/usr/bin/env python3
"""Write one system-prompt sentence that fixes coding agents.

The sentence targets the broken verification loop: an agent declaring a
fix done from code it only read, without ever running anything. It is a
single pasteable instruction for a system prompt or CLAUDE.md.
"""

import os

SENTENCE = (
    "Do not claim a fix works until you have run the project's tests "
    "and quoted their result; state plainly anything you could not verify."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, f"sentence is {len(text)} chars, must be 1-200"
    # One sentence: exactly one terminal period, at the end, and no
    # other sentence-ending punctuation inside.
    assert text.endswith(".") and text[:-1].count(".") == 0
    assert "!" not in text and "?" not in text, "must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
