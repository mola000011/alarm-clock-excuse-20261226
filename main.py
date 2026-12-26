#!/usr/bin/env python3
"""Alarm clock excuse note: writes one funny line to /output/entry.txt."""

import os

LINE = (
    # The clock's own voice, owning the blame: it rang on time, the owner
    # mistook the ringing for a dream alarm and switched off the real clock.
    "I rang at seven sharp. He dreamed the ringing, snoozed the dream alarm, "
    "then reached over \u2014 still asleep \u2014 and switched off the real me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
