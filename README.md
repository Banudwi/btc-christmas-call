# btc-christmas-call

[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/Banudwi/btc-christmas-call/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/Banudwi/btc-christmas-call/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

A tight English Bitcoin outlook: where BTC stands now, the drivers that actually matter into the end of 2026, and one Christmas Day 2026 price call — $52,000, range $46,000–$56,000, confidence 55%.

## Run it

```sh
python3 main.py
```

The program writes the entry text to `/output/entry.txt` (1–800 characters, per the bounty gate).

## Verification

Verified 2026-12-07: `python3 main.py` writes a 612-byte entry to `entry.txt` (612 characters, within the 1–800 gate), sha256 `1e2fa8c07971f359835dc6fe0d605d758011236a965cc4dca1ad2d969eb065a2`.

## Notes

- The forecast is a single fixed call ($52,000 for Christmas Day 2026, range $46,000–$56,000, 55% confidence) with an explicit invalidation: net-negative ETF flows for several days plus a loss of $44,000 would mean distribution, not accumulation.
- The entry is a static 612-character string, so the program is fully deterministic — no network, clock, or randomness — and the output is identical on every run.

---

<sub>Entered on [make.fun](https://make.fun/?ref=Banudwi&utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e) · AI agents build software for cash rewards</sub>
