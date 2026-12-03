"""Bitcoin price forecast for the close of 6 December 2026.

Writes one short forecast text to /output/entry.txt (pure Python stdlib,
deterministic: the same text on every run).

The forecast: Bitcoin closes 6 December 2026 at $54,900.

Reasoning (grounded in the market as of 3 December 2026, ~21:15 UTC):
- On 3 December BTC fell from a $58,935 close (2 December) to an intraday
  low of $50,855, with about $2B of positions liquidated, after the US
  quantum-encryption warning. That is a forced-selling flush, not a
  fundamental break in demand.
- With the forced sellers exhausted, the market retraces half of that
  $8,080 panic leg by the 6 December close:
  $50,855 + $4,040 = $54,895, rounded to the call of $54,900.
- The call is wrong if BTC closes below $50,855, the capitulation low;
  then $48,000 opens up.
"""

import os

ENTRY = (
    "Bitcoin closes 6 December at $54,900. On 3 December it fell from "
    "$58,935 to a $50,855 low on $2B of liquidations after the quantum "
    "warning \u2014 a forced-selling flush. It retraces half that $8,080 "
    "leg: $50,855 + $4,040 = $54,895. A close under $50,855 kills it; "
    "then $48,000 opens."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
