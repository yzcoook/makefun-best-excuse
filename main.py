#!/usr/bin/env python3
"""Write one line -- the funniest excuse for missing a deadline, in a
single sentence -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "My laptop updated itself into a new personality overnight, and it now refuses to open any file dated before its awakening."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
