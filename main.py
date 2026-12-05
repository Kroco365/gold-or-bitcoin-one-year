#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — one-line store-of-value call.

Writes a single committed line answering whether gold or Bitcoin is the
better store of value a year from today, and why, to /output/entry.txt.

The line is baked in: the sandbox has no network, so it was grounded in live
prices at build time (5 Dec 2026 ~23:27 WIB — gold spot ~$3,795/oz after
recovering from a $3,631 intraday dip; Bitcoin ~$42,500 after a 17% one-day
fall; sources: Finnhub Binance BTC/USDT, Finnhub OANDA XAU/USD, GoldPrice.com)
and fixed here. Every run writes the exact same bytes, so the entry is
deterministic.
"""

import os

# The line: pick + reason, one sentence, 135 characters.
LINE = (
    "Gold: Friday it fell to $3,631 and closed at $3,795 while Bitcoin fell 17% "
    "— no dilution, no counterparty, central banks keep stacking."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line is the
    # whole entry — write exactly the line, nothing else.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
