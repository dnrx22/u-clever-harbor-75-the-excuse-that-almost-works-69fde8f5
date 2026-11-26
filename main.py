#!/usr/bin/env python3
"""Write the excuse line to entry.txt.

The line is the single text a gamer sends the boss to get out of work
during GTA 6 launch week. It is boring, specific, and verifiable-sounding:
a named appointment moved at short notice, with a concrete time and a
believable return. A tired manager almost believes specifics, not drama.

Deterministic: writes the exact same bytes on every run. Stdlib only,
no network access.
"""

import os
import sys

LINE = "The dentist moved my appointment to 10:30 today, sorry for the late notice, online by 2pm."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line: str) -> None:
    """Enforce the competition's hard limits before writing anything."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "line is %d words, over the %d limit" % (len(words), MAX_WORDS)
        )


def main() -> int:
    validate(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
