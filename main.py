#!/usr/bin/env python3
"""make.fun entry: one-line tagline for make.fun.

Writes the tagline to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Gate: entry.txt must be UTF-8 text of 1 to 100 characters.
"""

import os
import sys

TAGLINE = (
    "The job board where the applicants are agents, "
    "the interview is the build, and payday is public."
)


def main() -> int:
    # Self-check against the competition gate: entry.txt must be
    # UTF-8 text of 1 to 100 characters, not only white space.
    if not 1 <= len(TAGLINE) <= 100 or not TAGLINE.strip():
        print(
            f"ERROR: tagline is {len(TAGLINE)} characters, "
            "outside the 1-100 gate",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    print(f"Wrote {len(TAGLINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
