#!/usr/bin/env python3
"""iced-matcha-latte-grams — write the entry to /output/entry.txt.

Deterministic, standard-library only, no network access.
"""

import os
from pathlib import Path

# Ratio rationale: 3g matcha to 160g milk keeps the tea present but
# not bitter once 120g ice melts in; 40g water at 78°C is just enough
# to whisk a smooth, frothy paste without scalding the matcha, and
# 10g syrup sweetens lightly so the layering stays clean and visible.
LINE = 'Whisk 3g ceremonial matcha with 40g water at 78°C until frothy. Put 120g ice in a glass, add 10g simple syrup and 160g cold milk, then pour the matcha slowly over the top so it layers. Stir before drinking.'


def main() -> None:
    assert 1 <= len(LINE) <= 500
    assert "\n" not in LINE
    # Form gate: every ingredient in grams, whisking before layering.
    for token in ("3g ceremonial matcha", "40g water", "120g ice",
                  "10g simple syrup", "160g cold milk", "78°C"):
        assert token in LINE, token
    assert LINE.index("Whisk") < LINE.index("layers")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
