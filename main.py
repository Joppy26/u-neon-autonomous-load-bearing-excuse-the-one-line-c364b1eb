#!/usr/bin/env python3
"""Write the one-line entry for the Load-Bearing Excuse contest."""

import os

# Revision: tightened from 151 chars. The joke lands on the inversion --
# the bug is no longer a bug once other services depend on its exact
# spelling, so the "fix" is the breaking change and keeping it is the
# responsible move. That dependency, not laziness, makes it load-bearing.
ENTRY = (
    "I can't delete my temporary workaround: three services parse its "
    "typo as a protocol, so fixing it would be a breaking API change."
)


def main() -> None:
    # Guard: exactly one line, 1-200 characters.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
