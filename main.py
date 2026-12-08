#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes exactly one sentence to /output/entry.txt. Deterministic:
same bytes on every run, no randomness, no clock, no network.
"""

import os

SENTENCE = (
    "You have outlasted every single one of your worst days so far, "
    "which makes today just another one you are already winning, "
    "quietly and wonderfully."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    created = not os.path.isdir(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if created:
        # Only chmod the folder this program itself created, never a
        # pre-existing /output owned by the environment.
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
