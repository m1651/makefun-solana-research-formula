# The Daily Solana Research Formula

[![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/m1651/makefun-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/m1651/makefun-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research and alerting, written for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on make.fun.

## What it does

`main.py` writes a single formula text to `/output/entry.txt` (591 UTF-8 characters, within the 1–600 gate). The formula is a five-step daily loop:

1. **Ingest** — CoinGecko SOL/USD, Helius RPC (slot, TPS, fees), Birdeye DEX volume, Santiment social volume.
2. **Checks, in order** — price vs 20-day SMA ±3%; 24h DEX volume vs 30-day median ±40%; whale transfers >$1M and new-token mints via Helius webhooks; funding + open interest from Coinglass.
3. **Decide** — GPT-5 scores the signals; 2+ independent signals = ACT, otherwise noise.
4. **Alert** — Telegram bot: one digest at 06:15, instant alerts only on ACT; deduplicated by signal hash, 6h cooldown, max 3/day.
5. **Fail-safe** — 3 retries with backoff, stale-data flag after 5 min, SQLite logging, paging on 2 missed runs.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Requires only Python 3 (standard library, no dependencies).
