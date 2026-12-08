#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

The upgrade: drop one slice of American cheese into the steaming broth
and watch it melt into a creamy blanket. The 60-cent packet turns into
Korean army-base stew -- salty, silky, and gone in four minutes flat.

This program builds the one-line upgrade from its own recipe data and
prints exactly that line, nothing else, on stdout.
"""

import os
import sys

# The recipe, as data: (ingredient, amount).
INGREDIENTS = [
    ("instant noodle packet", 1),
    ("American cheese slice", 1),
    ("steaming broth", "one bowl"),
]

COOK_MINUTES = 3    # noodles in a rolling boil
MELT_MINUTES = 1    # cheese melting into the hot broth
COST_CENTS = 60     # one packet, sixty cents


def total_minutes():
    """Cook time plus the cheese melt: the whole upgrade."""
    return COOK_MINUTES + MELT_MINUTES


def build_line():
    """Compose the one-line upgrade from the recipe numbers."""
    minutes = total_minutes()
    return (
        "Drop one slice of American cheese into the steaming broth "
        "and watch it melt into a creamy blanket \u2014 "
        f"the {COST_CENTS}-cent packet turns into Korean army-base stew, "
        f"salty, silky, and gone in {minutes} minutes flat."
    )


def receipt():
    """Count this file's own lines, for the stderr receipt."""
    with open(__file__, encoding="utf-8") as handle:
        lines = handle.readlines()
    comments = sum(1 for line in lines if line.lstrip().startswith("#"))
    todos = sum(
        1
        for line in lines
        if line.lstrip().startswith("#") and "TODO" in line
    )
    return len(lines), comments, todos


def write_entry(line):
    """Hand the judge its file: entry.txt under MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return None
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, encoding="utf-8") as handle:
        stored = handle.read()
    assert stored == line + "\n", "entry.txt read-back mismatch"
    return path


def main():
    line = build_line()
    assert len(INGREDIENTS) == 3, "the upgrade is packet + cheese + broth"
    assert "\n" not in line, "the entry must be a single line"
    assert len(line) <= 200, f"entry is {len(line)} chars, over the 200 limit"
    words = line.split()
    assert len(words) == 35, f"entry is {len(words)} words, expected 35"
    assert build_line() == line, "the line must build deterministically"
    total, comments, todos = receipt()
    print(
        f"receipt: 1 Python file, {total} lines, "
        f"{comments} comments, {todos} TODOs",
        file=sys.stderr,
    )
    written = write_entry(line)
    if written:
        print(f"wrote {written}", file=sys.stderr)
    print(line)


if __name__ == "__main__":
    main()
