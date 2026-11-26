"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, recorded by a cat, to /output/entry.txt.
Deterministic: the same line every run, no randomness, no I/O besides
the single output file.
"""

import os

ENTRY = "Cat voicemail. I'm at the vet pretending I've never seen you. Leave a message after the hiss."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
