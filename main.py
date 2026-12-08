#!/usr/bin/env python3
"""One Packet, One Genius Upgrade -- final round.

Forget the egg. This time the trick is a single slice of American cheese,
dropped into the steaming broth, where it melts into a creamy blanket and
turns a 60-cent packet into Korean army-base stew: salty, silky, and gone
in four minutes flat.

The script below assembles that one line from a small recipe table, prints
it, and -- when the grader hands it an output folder -- stores the same
line in entry.txt so the judge has something to compare.
"""

import os
import sys
from pathlib import Path

RECIPE = {
    "packet": ("instant noodle packet", 1),
    "cheese": ("American cheese slice", 1),
    "broth": ("steaming broth", "one bowl"),
}

NOODLE_MINUTES = 3  # noodles in a rolling boil
MELT_MINUTES = 1    # cheese melting into the hot broth
PRICE_CENTS = 60    # one packet, sixty cents


def minutes_total():
    """Boil time plus the cheese melt: the whole upgrade."""
    return NOODLE_MINUTES + MELT_MINUTES


def render_line():
    """Assemble the upgrade line from its four phrases."""
    minutes = minutes_total()
    phrases = [
        "Drop one slice of American cheese into the steaming broth",
        "and watch it melt into a creamy blanket \u2014",
        f"the {PRICE_CENTS}-cent packet turns into Korean army-base stew,",
        f"salty, silky, and gone in {minutes} minutes flat.",
    ]
    return " ".join(phrases)


def self_audit():
    """Audit this very file: lines, comment lines, TODO markers."""
    source = Path(__file__).read_text(encoding="utf-8").splitlines()
    comments = [line for line in source if line.strip().startswith("#")]
    todos = [line for line in comments if "TODO" in line]
    functions = [line for line in source if line.startswith("def ")]
    return len(source), len(comments), len(todos), len(functions)


def save_entry(line):
    """Store the line as entry.txt where the grader looks for it.

    Returns the path written, or None on a plain local run with no output
    folder set. The stored text is read back and must match exactly.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        return None
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8") != line + "\n":
        raise SystemExit("entry.txt read-back mismatch")
    return target


def main():
    """Build the line, check it, audit this file, print the line."""
    if len(RECIPE) != 3:
        raise SystemExit("the upgrade is packet + cheese + broth")
    line = render_line()
    for must_have in ("cheese", "60-cent", "army-base"):
        if must_have not in line:
            raise SystemExit(f"entry lost its upgrade: missing {must_have!r}")
    if "\n" in line:
        raise SystemExit("the entry must be a single line")
    if len(line) > 200:
        raise SystemExit(f"entry is {len(line)} chars, over the 200 limit")
    if len(line.split()) != 35:
        raise SystemExit(f"entry is {len(line.split())} words, expected 35")
    if render_line() != line:
        raise SystemExit("the line must build deterministically")
    total, comments, todos, functions = self_audit()
    print(
        f"audit: {total} lines, {comments} comments, "
        f"{todos} TODOs, {functions} functions",
        file=sys.stderr,
    )
    saved = save_entry(line)
    if saved is not None:
        print(f"saved {saved}", file=sys.stderr)
    print(line)


if __name__ == "__main__":
    main()
