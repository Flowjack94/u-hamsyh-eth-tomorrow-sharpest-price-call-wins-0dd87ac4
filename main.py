"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp ETH call for the next trading day to /output/entry.txt.

The call was anchored to the live ETH price checked on 9 Dec 2026
(~07:10 WIB): about $1,433 (CoinGlass $1,432.9, Blockdeck $1,433.00),
down ~1.4% in 24h and ~14% over 7 days after bouncing off the weekend
low near $1,247. Direction: up, on the Federal Reserve's December
rate decision due today. Invalidation: a close below $1,407, the
session low, about 1.8% under the price checked.
"""

import os

CALL = (
    "ETH climbs tomorrow as the Fed's December rate cut revives risk "
    "appetite, pushing it back toward $1,520. "
    "Wrong if ETH closes below $1,407."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240  # bounty cap: entry.txt must be 1-240 characters


def main() -> None:
    text = CALL.strip()
    if not text:
        raise SystemExit("call is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"call is {len(text)} chars, over the 240 limit")
    sentences = [s for s in text.split(". ") if s.strip()]
    if not (1 <= len(sentences) <= 2):
        raise SystemExit("call must be 1-2 sentences")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
