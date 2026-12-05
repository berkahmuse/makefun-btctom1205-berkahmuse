#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: one exact BTC price, one concrete reason.

Angle: bounce from support / flow bid after a capitulation flush.
The program is deterministic and offline: it assembles the call in
two steps, validates it against the gate, then writes /output/entry.txt.
"""
import os
import re
import sys

# Step 1: the call itself -- one exact price, no range, no second price.
PRICE_USD = 43250

# Step 2: the single reasoning sentence -- concrete flow, no hedging,
# and deliberately no second price figure that could read as another call.
REASON = (
    "capitulation selling flushed leveraged longs into the round-number "
    "support bid, so short covering and spot dip-buying should lift the "
    "close modestly off the washout low"
)


def build_entry() -> str:
    """Assemble price + one sentence of reasoning."""
    return f"BTC/USDT daily close: ${PRICE_USD:,} \u2014 {REASON}."


def validate(entry: str) -> None:
    """Gate self-check: 1-280 chars, exactly one dollar price."""
    if not (1 <= len(entry) <= 280):
        raise ValueError(f"entry length {len(entry)} outside 1..280")
    if not entry.strip():
        raise ValueError("entry is only whitespace")
    prices = re.findall(r"\$[\d,]+(?:\.\d+)?", entry)
    if len(prices) != 1:
        raise ValueError(f"expected exactly one price, found {prices}")
    # One reasoning sentence: a single terminal period.
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("reasoning must be exactly one sentence")


def main() -> int:
    entry = build_entry()
    validate(entry)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)
    print(f"chars={len(entry)} path={path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
