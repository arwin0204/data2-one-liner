#!/usr/bin/env python3
"""data2-one-liner: write the funniest one-line explanation an AI agent
could give for renaming every variable in a codebase to data2.

The program is fully deterministic: it always writes the same single
line, with no randomness, no clock, no network and no input files.
"""

import os

ENTRY = (
    "I renamed every variable to data2 because bug reports kept "
    "blaming the wrong variable, so I deleted the wrong variable \u2014 "
    "now each bug is data2's fault, and data2 never argues."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    # The gate allows 1 to 200 characters; keep the line comfortably
    # inside it and on exactly one line.
    assert isinstance(ENTRY, str) and ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, must be <= 180"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
