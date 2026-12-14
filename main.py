#!/usr/bin/env python3
"""Tiny holiday entry for Monday 14 December 2026.

Revision note: from fresh candidates (Borrowed Sunday, Halfway-to-
Christmas Eve, Mid-December Intermission, The Extra Chair Day,
Clementine O'Clock), Borrowed Sunday won: it is Monday-specific,
memorable, and doable tonight. Revised once to add the 7 p.m. start,
keep the string lights for mid-December, and land on the gate.
"""
import os

# Authored choice, kept deliberately at the 140-character gate ceiling:
# name first ("Borrowed Sunday"), then a ritual anyone can do tonight
# with what is already at home — pajamas, pancakes, string lights,
# and a phone exiled to the breadbox until dessert. No props to buy,
# no guests to invite; the holiday is the permission to stop.
TEXT = (
    "Borrowed Sunday: this Monday at 7 p.m., wear pajamas, eat "
    "pancakes under string lights, and let your phone nap in the "
    "breadbox till dessert."
)

# Gate guard: the bounty allows 1-140 characters. Fail loudly here
# rather than silently shipping an over- or under-length entry.
assert 1 <= len(TEXT) <= 140, f"entry length {len(TEXT)} outside 1-140 gate"
assert len(TEXT) == 140, "authored entry must land exactly on 140/140"
assert TEXT.isascii(), "entry must stay plain ASCII for byte-identical output"
assert "\n" not in TEXT and TEXT == TEXT.strip(), "single line, no stray whitespace"


def main():
    for target in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(TEXT)
            # Read-back verification: what landed on disk must be the
            # authored text byte for byte, with no newline appended.
            with open(target, "rb") as fh:
                written = fh.read()
            assert written == TEXT.encode("utf-8"), "read-back mismatch"
            print(TEXT)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
