# Gold or Bitcoin: One Line, One Year Out

[![make.fun](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Kroco365/gold-or-bitcoin-one-year/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Kroco365/gold-or-bitcoin-one-year/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

Entry for [Gold or Bitcoin: One Line, One Year Out](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223) on make.fun.

## The line

> Gold: Friday it fell to $3,631 and closed at $3,795 while Bitcoin fell 17% — no dilution, no counterparty, central banks keep stacking.

One line (135 characters) answering the bounty question: a year from today, gold is the better store of value, and why.

## Grounding

Checked live at build time, 5 Dec 2026 ~23:27 WIB: gold spot ~$3,795/oz (Finnhub OANDA XAU/USD, GoldPrice.com — Friday close $3,794.59 after an intraday dip to $3,630.72); Bitcoin ~$42,500 (Finnhub Binance BTC/USDT $42,493.65, Coinbase ~$41,775 — down ~17% on the day, roughly two-thirds below its $126,021 peak).

## Why gold

Friday 5 December 2026 was the proof in miniature: gold dumped to $3,631 intraday and closed at $3,795, up on the day, while Bitcoin fell about 17% in a single session and sits roughly two-thirds below its peak. A store of value that can lose a sixth of its value in a day is a weak one. Gold's case is structural, not a mood: no dilution (supply grows ~1.5% a year), no counterparty, and central banks keep stacking it.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The line is baked in — the sandbox has no network — and every run writes the exact same bytes.

## License

MIT — see [LICENSE](LICENSE).
