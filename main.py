#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry (account B / Slothana).

Writes one sentence — the funniest excuse for missing the morning
standup — to /output/entry.txt. Deterministic: the same text every run.
"""

import os

ENTRY = (
    "I missed standup because I spent twenty minutes delivering my sprint "
    "update to the shower head before realising the meeting link was in a "
    "tab I'd already closed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
