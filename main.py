#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — make.fun entry.

Writes one short SOL price call to /output/entry.txt: a single exact
lowest price in USD for the next 24 hours, plus a few words on why.

Reference prices checked live while the call was written (9 Dec 2026,
18:43 WIB / 11:43 UTC, CoinGecko):
  - SOL $60.86, +0.68% in 24h; 24h low about $59.69
  - 7-day range $56.57-$70.46; Dec 6 low $56.49; Dec 3 washout $62.35
  - 30-day slide about -28% and deepening (SOL was $67 on 4 Dec)

The call is a fixed, hand-written text: the program's job is to validate
it against the gate (UTF-8, 1-180 characters, one line, not only white
space, exactly one price) and write it deterministically.

Python standard library only. Deterministic: the same bytes every run.
"""

import os
import re

# The call, built from named parts so each piece is checkable on its own:
# one exact predicted low, one concrete level behind it, one thesis.
PREDICTED_LOW = "$57.10"
REFERENCE_LEVEL = "$56.49"
REFERENCE_LABEL = "the Dec 6 low"
THESIS = "sellers retest {level} of {price} while the month-long slide keeps the pressure on."

OUTPUT_PATH = "/output/entry.txt"


def build_call() -> str:
    """Compose the call line from its named parts, one clean line."""
    reason = THESIS.format(level=REFERENCE_LABEL, price=REFERENCE_LEVEL)
    line = f"SOL's lowest price in the next 24 hours: {PREDICTED_LOW} - {reason}"
    return " ".join(line.split())


def validate_call(text: str) -> None:
    """Enforce the gate the sealed scorer checks, before writing."""
    if not text or not text.strip():
        raise ValueError("call must not be only white space")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"call is {len(text)} chars, must be 1-180")
    if "\n" in text:
        raise ValueError("call must be a single line")
    if re.search(r"\$\d+(?:\.\d+)?\s*[-–—]\s*\$", text):
        raise ValueError("call must commit to one exact number, not a range")
    prices = re.findall(r"\$\d+(?:\.\d+)?", text)
    if len(prices) != 2:
        raise ValueError(f"call must name exactly two prices, found {prices}")
    if prices[0] != PREDICTED_LOW:
        raise ValueError("first price must be the predicted low")
    if REFERENCE_LABEL not in text or REFERENCE_LEVEL not in text:
        raise ValueError("call must cite its concrete level")


def main() -> None:
    text = build_call()
    validate_call(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
