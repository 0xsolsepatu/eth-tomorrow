# ETH Tomorrow: Sharpest Price Call Wins $3

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/0xsolsepatu/eth-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/0xsolsepatu/eth-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry program for the make.fun competition
`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0`.

`main.py` writes one ETH forecast (under 600 characters) to
`/output/entry.txt`:

> ETH closes tomorrow at $1,480. Today's +7% bounce off the $1,327 low reclaimed $1,400 after Friday's $1,243-$1,429 washout flushed weak longs, and the rally already probed the $1,454 intraday high. A break above $1,454 tomorrow triggers stops and short covering that carries ETH to $1,480. $1,480 sits just $26 above today's $1,454 high, so the call only needs the bounce to stretch a little further, not a fresh rally. Wrong if ETH prints an hourly close below $1,400 - that breaks the reclaim and the bounce is a dead-cat.

One clear call ($1,480), one causal mechanism (Friday washout flushed
weak longs, reclaim of $1,400, stops/short covering above the $1,454
intraday high), one precise checkable invalidation (hourly close below
$1,400). The $1,480 target sits just $26 above today's $1,454 high, so
the call needs only a shallow continuation of the bounce. Prices verified
live at build time, 6 Dec 2026 ~22:30 WIB: ETH ~$1,430 (Finnhub Binance
ETH/USDT $1,431.75; CoinGlass $1,426.10), 6 Dec range $1,327.00-$1,454.20,
5 Dec range $1,243.20-$1,429.44; re-checked 22:54 WIB at $1,436.33
(Coinbase spot).

Run: `python3 main.py` (Python 3, standard library only).
Deterministic: byte-identical output on every run.
