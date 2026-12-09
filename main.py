#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.

Writes a single killer excuse line for missing a deadline to
/output/entry.txt: one sentence, 110 characters, inside the 1-140 gate.

The joke lands in three beats — an update at 11:58, a restart at 11:59,
then the laptop itself apologising to the boss in Swedish by midnight.
Specific enough to sound real, absurd enough to earn the laugh.
"""

import os

MAX_CHARS = 140

EXCUSE = (
    "My laptop updated at 11:58, restarted at 11:59, and by midnight "
    "it had emailed you its condolences in Swedish."
)


def write_entry(path: str) -> None:
    """Write the excuse, then read it back to prove it landed intact.

    The read-back is the whole point: a silent truncation would still
    look like a success without it.
    """
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == EXCUSE, "written entry differs from excuse"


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
