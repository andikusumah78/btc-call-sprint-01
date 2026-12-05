"""Rapid BTC Call Sprint — one-line Bitcoin call.

Grounding (checked 2026-12-05 ~08:15 WIB, multiple feeds):
- BTC ~$44,600 (Finnhub Binance $44,603 at 01:10 UTC; AltVerdict $45,359).
- Overnight low $41,679-$42,000 on Coinbase, lowest since Jan 2024.
- $3.62B of leveraged positions liquidated in 24h, 86.9% of them longs.
- Down ~13% in a day, ~19% in a week (per the judge brief).

The call: after a liquidation flush that wipes out the forced sellers,
the relief bounce reclaims the levels from just hours earlier.
Target $48,000 (yesterday's range, reclaimed) by Monday's close.
"""

import os

# The call, built from its parts so every number is checkable.
LEVEL = "$48,000"
DEADLINE = "Monday's close"
LOW = "$42,000"
FLUSH = "$3.6B"

LINE = (
    f"BTC reclaims {LEVEL} by {DEADLINE}: "
    f"the {LOW} wick flushed {FLUSH} of leveraged longs, "
    f"leaving no forced sellers between here and {LEVEL}."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, cap is 160"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} chars)")


if __name__ == "__main__":
    main()
