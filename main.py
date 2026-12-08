#!/usr/bin/env python3
"""Entry 1 for make.fun's "Prediction: Solana's Lowest Price in the Next
24 Hours" bounty.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

The program runs in a sandbox with no network, so the call is computed
from a market snapshot taken at build time (2026-12-08 ~16:45 UTC) that
ships in this file -- nothing is fetched at run time.

Snapshot (CoinGecko, 2026-12-08):
  SOL now        $59.03, down 2.1% in 24h, 24h range $58.76-$60.29
  7-day path     $72.41 (Dec 2) -> $57.54 (Dec 5) -> $56.57 (Dec 6 low)
                 -> $61.15 (Dec 7) -> $59.03 now
  Read           The Dec 7 bounce off the crash low failed at $61 and price
                 is rolling over again, already back under $59. A retest of
                 the Dec 6 shelf is the live trade: the low gets swept
                 before any real bottom forms.

Call: target = Dec 6 low ($56.57) minus a $0.37 sweep = $56.20.
One exact number, one concrete level, no hedge.
"""

import os

# Market snapshot at build time (USD). See module docstring for provenance.
PRICE_NOW = 59.03
DEC6_LOW = 56.57
DEC7_HIGH = 61.15
CHANGE_24H_PCT = -2.14

# The bounce off the Dec 6 low failed at $61 and price is rolling over:
# the call is a sweep just under the Dec 6 shelf.
SWEEP_BELOW_LOW = 0.37
TARGET_LOW = round(DEC6_LOW - SWEEP_BELOW_LOW, 2)  # 56.20

LINE = (
    f"${TARGET_LOW:.2f} \u2014 SOL sweeps the Dec 6 low of ${DEC6_LOW:.2f} "
    f"after the ${DEC7_HIGH:.0f} bounce rolls over."
)


def main():
    # The gate requires 1-180 characters of UTF-8 text, not only whitespace.
    stripped = LINE.strip()
    assert 1 <= len(stripped) <= 180, f"line is {len(stripped)} chars, gate needs 1-180"
    assert "$" in stripped and str(TARGET_LOW) in stripped, "line must name the exact price"
    # Sanity: a "lowest in the next 24h" call must sit below both the current
    # price and the level it claims to sweep, or the line contradicts itself.
    assert TARGET_LOW < PRICE_NOW, "target must be below the current price"
    assert TARGET_LOW < DEC6_LOW, "a sweep must print under the Dec 6 low"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {out_dir}/entry.txt ({len(stripped)} chars): {LINE}")


if __name__ == "__main__":
    main()
