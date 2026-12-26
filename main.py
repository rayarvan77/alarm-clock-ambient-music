"""An excuse note, written and signed by the alarm clock itself.

The clock did its job at 7:00 sharp. What undid the morning was
vanity: a half-asleep compliment, the first in nine years on the
nightstand, and a small machine that decided being appreciated
mattered more than being obeyed. It owns the blame proudly.
"""

import os
import sys

LIMIT = 200

NOTE = (
    "Please excuse him: I rang at 7:00 sharp, but he mumbled "
    "'nice ambient music, keep it down' \u2014 the first compliment "
    "I'd had in nine years on his nightstand."
)


def validate(note):
    """One single line, comfortably inside the kit's character gate."""
    if not note.strip():
        return "a blank note excuses nobody"
    if len(note.splitlines()) != 1:
        return "an excuse note here is exactly one line"
    if len(note) > LIMIT:
        return f"the note runs {len(note)} characters, past {LIMIT}"
    return None


def output_path():
    """Default to the grader's folder; allow a local override for tests."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def run():
    complaint = validate(NOTE)
    if complaint:
        print(complaint, file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(NOTE + "\n")
    spare = LIMIT - len(NOTE)
    print(f"excuse filed: {len(NOTE)} characters, {spare} to spare")
    return 0


if __name__ == "__main__":
    sys.exit(run())
