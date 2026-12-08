#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A practical AI workflow formula for automating daily Solana market
research and alerting. Writes the formula as a single text to
/output/entry.txt (the competition gate requires 1-600 UTF-8 chars).
"""

import os

FORMULA = (
    "DAILY SOL FORMULA - 06:00 UTC cron. "
    "1) INGEST: CoinGecko SOL/USD, Helius RPC (slot, TPS, fees), "
    "Birdeye DEX volume, Santiment social volume. "
    "2) CHECKS in order: price vs 20d SMA +/-3%; 24h DEX vol vs 30d median +/-40%; "
    "whale transfers >$1M and new-token mints (Helius webhooks); funding + open interest (Coinglass). "
    "3) DECIDE: GPT-5 scores signals, 2+ independent = ACT, else noise. "
    "4) ALERT: Telegram bot, one digest 06:15, instant only on ACT; dedupe by signal hash, 6h cooldown, max 3/day. "
    "5) FAIL-SAFE: retry 3x with backoff, flag stale data >5 min, log to SQLite, page on 2 missed runs."
)

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = FORMULA.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")

if __name__ == "__main__":
    main()
