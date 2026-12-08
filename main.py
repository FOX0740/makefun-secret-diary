#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one brutally honest diary sentence to /output/entry.txt.
"""

import os

ENTRY = "My boss asks me to think outside the box, then spends every review dragging my ideas back inside it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the gate requires 1-280 UTF-8 characters,
    # not only white space.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 280, "entry length %d outside 1-280 gate" % len(written)
    assert written.strip(), "entry is only white space"
    print(ENTRY)

if __name__ == "__main__":
    main()
