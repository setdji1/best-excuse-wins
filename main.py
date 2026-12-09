#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.

Writes one killer line: the funniest excuse for missing a deadline,
to /output/entry.txt (1-140 characters, a single sentence).

The line escalates in three beats — an update, a restart, then the
laptop itself apologising to the boss in Swedish — specific enough to
sound real, absurd enough to earn the laugh.
"""

import os

MAX_CHARS = 140

EXCUSE = (
    "My laptop updated at 11:58, restarted at 11:59, and by midnight "
    "it had emailed you its condolences in Swedish."
)


def write_entry(path: str) -> None:
    """Write the excuse and verify the written bytes match it exactly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == EXCUSE, "written entry differs from excuse"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(EXCUSE) <= MAX_CHARS, "excuse must be 1-140 characters"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        write_entry(os.path.join(output_dir, "entry.txt"))
    except OSError:
        # Fallback for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        write_entry(os.path.join("output", "entry.txt"))


if __name__ == "__main__":
    main()
