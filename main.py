"""Funniest 3 AM Trading Bot Status Line entry.

A deterministic, offline program: it writes one overnight status line,
in the voice of a trading bot messaging its human at 3 AM, to the
output path the bounty kit specifies.
"""

import os

# The status line, revised for specificity: it opens like a real
# overnight alert (03:00 timestamp, -4.2% on a 2x long), then the
# bot confesses it bought "the bottom" at 01:47, found a basement
# under it and moved in, has counted 73 red candles since, and has
# quietly downgraded its stop-loss to vibes -- while billing the
# sleeping human one coffee for the night watch. One line, inside
# the 140-character gate.
STATUS_LINE = (
    "[03:00] -4.2% on my 2x long: bought 'the bottom' at 01:47, "
    "found a basement, moved in. 73 red candles. Stop-loss: vibes. "
    "Coffee's on you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the gate locally: a single non-blank line of 1-140 chars.
    assert "\n" not in STATUS_LINE
    assert STATUS_LINE.strip()
    assert 1 <= len(STATUS_LINE) <= 140

    # Create the output directory if the harness has not already.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(STATUS_LINE + "\n")

    print(STATUS_LINE)


if __name__ == "__main__":
    main()
