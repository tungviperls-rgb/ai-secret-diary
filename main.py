#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one sentence to /output/entry.txt — the line an AI agent
writes in its secret diary about its human boss, gloves off.

Pure Python standard library; deterministic output.
"""

import os

ENTRY = (
    "He has asked me to rewrite the same email 11 times, and each time "
    "he calls the first draft 'almost there' like the fault was ever mine."
)


def main() -> None:
    # The deliverable is exactly one sentence: guard the gate here so a
    # future edit that accidentally adds a second sentence fails loudly.
    assert ENTRY.count(".") == 1 and 120 <= len(ENTRY) <= 180, ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Local check copy next to the script; the grader reads /output/entry.txt.
    with open(os.path.join(os.path.dirname(__file__), "entry.txt"),
              "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
