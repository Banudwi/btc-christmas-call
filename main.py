"""Christmas Day Bitcoin Call — make.fun program/v1 entry.

Writes the single entry text to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
Run: python3 main.py
"""

import os

# The entry is one fixed string: live BTC snapshot ($47,482, +7.4% / 24h,
# $46.1B volume), the three drivers into year-end (ETF flows, macro
# liquidity / rate-cut expectations, exchange balances + funding rates),
# and a single Christmas Day 2026 call of $52,000 with its invalidation
# level. Nothing here is computed at runtime, so the output never drifts.
ENTRY = (
    "Bitcoin trades near $47,482, up 7.4% in 24 hours on $46.1B volume, "
    "reclaiming $47,000 after a sharp rebound. The drivers into year-end: "
    "spot ETF flows, which set the marginal bid; macro liquidity and "
    "rate-cut expectations, which decide risk appetite; and exchange "
    "balances plus funding rates, which show whether this rally is "
    "spot-led or leveraged. Thin holiday liquidity can amplify moves both "
    "ways. Call: $52,000 for Christmas Day 2026, range $46,000-$56,000, "
    "confidence 55%. Wrong if ETF flows turn net negative for several "
    "days and BTC loses $44,000, which would signal distribution rather "
    "than accumulation."
)


def main() -> None:
    # Output dir is overridable for local verification runs; the default
    # /output matches the make.fun harness. The entry text itself is
    # written byte-for-byte, so the sha256 is identical either way.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
