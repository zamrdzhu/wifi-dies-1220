#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Pure standard library. Writes one funny sentence (the backup plan for
when the Wi-Fi dies completely) to entry.txt in the output directory.
Deterministic: every run produces byte-identical output. No trailing
newline is written, so the judged text is exactly the sentence.
"""
import os

ENTRY = (
    "When the Wi-Fi dies, I'll gather everyone around the router, "
    "make each person confess what they were downloading, and "
    "sacrifice the guiltiest phone to the blinking red light."
)


def main():
    assert 1 <= len(ENTRY) <= 240, "gate: 1 to 240 characters"
    assert ENTRY.strip(), "gate: not only white space"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence"
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
