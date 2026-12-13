#!/usr/bin/env python3
"""Write one entry for "Funniest One-Line Excuse: A 400-Line Config File to Print Hello World" to /output/entry.txt.

The entry is "Enterprise-Grade Abandonment Issues": plain UTF-8 text under the 300-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = 'Hello World deserved enterprise-grade abandonment issues: 400 lines of retries, feature flags and YAML so one greeting could fail in production with full observability.'


def main():
    assert 1 <= len(ENTRY) <= 300, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
