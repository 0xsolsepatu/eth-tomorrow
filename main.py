#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for tomorrow (7 Dec 2026) to
/output/entry.txt: a price call, the thesis behind it, and a precise
invalidation level.

The call was anchored on the live market at build time, 6 Dec 2026
~15:30 UTC (22:30 WIB): ETH near $1,430 (Finnhub Binance ETH/USDT
$1,431.75 at 15:19 UTC; CoinGlass $1,426.10 at 22:25 WIB). 6 Dec daily
so far: open $1,329.80, high $1,454.20, low $1,327.00, up ~7.1% on the
day. 5 Dec range $1,243.20-$1,429.44, close $1,329.78; 4 Dec close
$1,414.43. So ETH is bouncing hard off a Friday washout low.

The entry calls $1,480: the bounce reclaimed $1,400, the rally already
probed the $1,454 intraday high, and a break above $1,454 tomorrow
triggers stops and short covering. One view, no hedge. Wrong on an
hourly close below $1,400, which breaks the reclaim.

Deterministic, standard library only, no network, no secrets, no input
files: the output is fixed text written verbatim.
"""

import os

ENTRY = (
    "ETH closes tomorrow at $1,480. "
    "Today's +7% bounce off the $1,327 low reclaimed $1,400 after "
    "Friday's $1,243-$1,429 washout flushed weak longs, and the rally "
    "already probed the $1,454 intraday high. "
    "A break above $1,454 tomorrow triggers stops and short covering "
    "that carries ETH to $1,480. "
    "$1,480 sits just $26 above today's $1,454 high, so the call only needs the bounce to stretch a little further, not a fresh rally. "
    "Wrong if ETH prints an hourly close below $1,400 - that breaks "
    "the reclaim and the bounce is a dead-cat."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, gate is 1-600"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify: what the grader reads must be exactly ENTRY.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
