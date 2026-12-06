#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact price call plus one sentence of reasoning to
/output/entry.txt. Deterministic: no clock, no randomness, no network.
"""
import os

ENTRY = (
    "$45,279. After a 14.5% rebound from the $40,843 December 5 low, "
    "Bitcoin stalls at the 23.6% retracement of the $59,641-$40,843 crash "
    "leg as traders de-risk ahead of the December 9 Fed rate decision."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
