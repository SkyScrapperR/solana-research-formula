#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the daily Solana market-research workflow formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

The formula itself is the entry: a practical, ordered AI workflow a
quantitative research desk could put into daily production. It names its
data sources (CoinGecko, Binance, Helius, pump.fun, SolanaFM, LunarCrush,
X), its model (GPT-4o-mini), its scoring rule, its alert thresholds and
routing, and how it survives a quiet Sunday, a violent day, and a dead
RPC endpoint. Deterministic, standard library only.
"""

import os

ENTRY = (
    "06:00 UTC cron runs research.py: 1) Price: CoinGecko SOL/USD + "
    "Binance SOLUSDT 1m klines, volume vs 30d mean. 2) On-chain: Helius "
    "RPC getSlot, pump.fun mints, SolanaFM addresses. 3) Sentiment: "
    "LunarCrush Galaxy Score, X 'SOL' top 50; GPT-4o-mini scores 0-10. "
    "Score=0.4*price-z+0.3*onchain-z+0.3*sentiment-z (z vs 30d). Alert "
    "Telegram if |score|>=2, price \u00b15%/1h, or mints +3\u03c3: dedup "
    "symbol+signal+hour, 4h cooldown, max 3/day. Sunday quiet: 18:00 "
    "'no signal' digest. Volatile: 15-min rechecks. Fail: 3 retries, "
    "5s backoff; RPC down \u2192 PagerDuty 'pipeline down', never "
    "silent. Cost cap $0.50/day."
)


def main() -> None:
    # Self-check the competition gate before writing: the entry must be
    # UTF-8 text of 1 to 600 characters, not only white space. Fail loudly
    # here instead of shipping an entry the gate would refuse.
    if not ENTRY.strip() or len(ENTRY) > 600:
        raise SystemExit(
            "entry fails the 1-600 character gate: %d characters" % len(ENTRY)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
