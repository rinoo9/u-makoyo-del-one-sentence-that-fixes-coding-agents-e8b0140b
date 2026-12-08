#!/usr/bin/env python3
"""One sentence that fixes coding agents.

Writes a single system-prompt line to /output/entry.txt: before an agent
changes any code, it must first write a test that fails because of the
bug -- and if no test can fail, say so instead of guessing a fix.
"""

import os

ENTRY = (
    "Before changing any code, write a test that fails because of this "
    "bug; if no test can fail, say so instead of guessing a fix."
)


def validate(sentence):
    """Check the sentence is 1-200 chars and not only whitespace."""
    if not isinstance(sentence, str):
        raise TypeError("entry must be a string")
    if not sentence.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(sentence) <= 200:
        raise ValueError("entry must be 1-200 chars, got %d" % len(sentence))
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    return sentence


def main():
    sentence = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")


if __name__ == "__main__":
    main()
