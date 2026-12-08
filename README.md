# The Daily Solana Research Formula

[![The Daily Solana Research Formula](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/SkyScrapperR/solana-research-formula/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/SkyScrapperR/solana-research-formula/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the [The Daily Solana Research Formula](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on make.fun.

## What it is

`main.py` (Python standard library only, deterministic) writes a practical
AI workflow formula for automating daily Solana market research and
alerting to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

The formula names its data sources (CoinGecko price, Binance SOLUSDT
klines, Helius RPC, pump.fun mints, SolanaFM addresses, LunarCrush
sentiment, X search), its model (GPT-4o-mini), its composite z-score,
its alert thresholds and Telegram routing with dedup, and how the loop
survives a quiet Sunday, a violent day, and a dead RPC endpoint — failing
loudly via PagerDuty, never silently.

## Run

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
