#!/usr/bin/env python3
"""One-line office joke for make.fun's "One-Line Office Joke Laugh-Off".

The program writes a single original joke about office life to
/output/entry.txt -- one line, well under the 200-character gate.

The joke: the office plant is the only honest performance reviewer.
It wilts every time the manager says "we're like a family here" --
the plant reacts to the corporate-family line the way every worker
wishes they could. Setup first, turn last, no network, no randomness.
"""

import os

JOKE = (
    "The office plant is the only honest performance reviewer \u2014 "
    "it wilts every time my manager says we\u2019re like a family here."
)

# The gate accepts 1-200 characters, a single line, not only whitespace.
MAX_CHARS = 200


def main() -> int:
    if not JOKE.strip() or "\n" in JOKE or len(JOKE) > MAX_CHARS:
        raise ValueError("joke fails the 1-200 character single-line gate")
    # The grader runs the program with its own /output; honour an
    # OUTPUT_DIR override so the entry can be simulated locally too.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.umask(0o022)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    # The grader collects /output as another user: leave the file
    # world-readable before exiting.
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
