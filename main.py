#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Deterministic: no randomness, no network, no input files.
"""

import os

ENTRY_TEXT = (
    "The Wi-Fi password lives on a sticky note under the router \u2014 "
    "the most secure place in the house, since nobody here has ever "
    "looked under it."
)


MAX_CHARS = 140


def main() -> None:
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY_TEXT)} chars, over the {MAX_CHARS} limit")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
