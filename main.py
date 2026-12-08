"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes the chosen one-liner to /output/entry.txt.
Pure Python standard library only; no third-party imports.
"""

import os

SENTENCE = (
    "If you can't point to the file, line, and output that prove it works, "
    "write 'unverified', not 'done'."
)


def main():
    sentence = SENTENCE.strip()
    assert 1 <= len(sentence) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
