#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one single-line dating-app bio a robot vacuum cleaner would post
about itself to /output/entry.txt.
Offline, deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Intimacy, to me, is letting someone empty my dustbin. "
    "Swipe right if you're ready for that kind of commitment."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of 1-160"
    assert "\n" not in text, "must be one line"
    assert text.strip() == text and text, "must not be whitespace-only"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
