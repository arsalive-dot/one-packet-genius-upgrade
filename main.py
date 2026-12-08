#!/usr/bin/env python3
"""Write one vivid sentence naming the single best instant-noodle upgrade."""

import os
import stat

ENTRY = (
    "Toast the dry noodle block in sesame oil until it smells nutty and the "
    "edges crisp, then add the water, and the broth comes out deeper and "
    "darker than any packet has a right to be."
)


def main():
    # Gate: the entry must be 1-180 characters of UTF-8 text.
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(ENTRY))
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    final_path = "/output/entry.txt"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
