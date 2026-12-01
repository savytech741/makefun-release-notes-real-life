#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty
u-mgwals-release-notes-from-real-life-d5b2f040.

The deliverable is a single changelog line, at most 160 characters, for an
everyday human habit framed as a shipped fix: the snooze button's "just five
more minutes" quietly compiling into forty-five minutes and a missed bus.

The program prints the line and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./entry.txt locally).
"""

import os

ENTRY = (
    "v2.1.0: fixed a bug where 'just five more minutes' in bed silently "
    "compiled into forty-five minutes and a missed bus."
)

MAX_LENGTH = 160

if len(ENTRY) > MAX_LENGTH:
    raise SystemExit(
        f"Entry is {len(ENTRY)} characters, over the {MAX_LENGTH} limit."
    )


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
