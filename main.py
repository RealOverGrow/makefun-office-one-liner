#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes one original joke about office life to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3 stdlib only, no network.
The gate is asserted in-code: UTF-8 text, 1 to 280 characters,
not only whitespace, exactly one line.
"""

import os

JOKE = (
    "I asked Priya for the Q3 deck and she sent me a 214-slide file "
    "named FINAL_v9_REAL.xlsx, then a Slack message saying "
    "'don't open slide 96, it's haunted.'"
)

def main() -> None:
    text = JOKE.strip()
    # Gate, asserted in the entry program itself:
    # one line, UTF-8, 1-280 characters, not only whitespace.
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
