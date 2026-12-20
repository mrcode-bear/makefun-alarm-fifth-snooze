"""The alarm clock texts back after the fifth snooze.

The joke is the gap between last night's ambitious promise (a brand-new
6 a.m. self) and this morning's reality: five snoozes later, the blanket
has effectively won custody, and the 9 a.m. meeting is about to find out.
The clock reports it like a tired witness filing a custody update, not a
generic "wake up" shout.
"""

import os

LINE = (
    "I watched last night's '6 a.m. new me' hit snooze five times "
    "— tell your 9 a.m. meeting the blanket has custody now."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) < 140, "entry must be under 140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
