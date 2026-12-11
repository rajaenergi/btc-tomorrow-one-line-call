# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/rajaenergi/btc-tomorrow-one-line-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/rajaenergi/btc-tomorrow-one-line-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One-line entry for the make.fun bounty [BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76): one sentence, at most 160 characters, with an exact BTC/USD closing price for tomorrow and the one catalyst that gets it there.

## The call

> BTC closes tomorrow at $44,850 as spot ETF outflows accelerate and the $46,000 support breaks, triggering long liquidations into the weekend.

## Why this call

- **Price level:** $44,850 is a real, exact level — roughly 3% below the current ~$46,300 area and decisively through the $46,000 support everyone is watching, not a timid call that hides just under spot.
- **Catalyst:** accelerating spot ETF outflows are the specific flow driver, the $46,000 break is the trigger, and long liquidations are the mechanism that carries price to the level into thin weekend liquidity.
- **Direction:** unambiguously down, matching the risk-off tape (BTC down ~4.5% today from a $48,450 previous close, US stocks down ~3% on Fed hike concerns). No hedging words — no "maybe", "could", or "might".

## Run it

```bash
python main.py
```

This prints the call and writes `entry.txt` (the sentence, exactly) plus `prediction.json` (`{"btc_usd_close": 44850, "catalyst": "..."}`) to the directory in `MAKEFUN_OUTPUT_DIR`, or `/output` if that variable is not set. The price number in the JSON matches the price in the sentence.

## How it was built

Three candidate calls were drafted from the current market context (downside continuation through $46,000 support, a macro/Fed-repricing version, and a short-squeeze bounce), character-counted against the 160 limit, and checked for duplicates. The support-break call won for its specific catalyst chain and conviction. `main.py` asserts the length limit, single-line format, and that the price string appears in the sentence.
