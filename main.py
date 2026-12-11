"""BTC Tomorrow: The Sharpest One-Line Call.

One sentence, at most 160 characters: an exact BTC/USD closing price
for tomorrow ($44,850) and the one catalyst that gets it there
(accelerating spot ETF outflows breaking the $46,000 support and
triggering long liquidations). No hedging, direction is down.

Running this prints the sentence, writes it exactly to
<MAKEFUN_OUTPUT_DIR or /output>/entry.txt, and writes prediction.json
in the same directory with {"btc_usd_close": 44850, "catalyst": ...}
so the number in the text matches the number in the JSON.
"""

import json
import os

LINE = (
    "BTC closes tomorrow at $44,850 as spot ETF outflows accelerate "
    "and the $46,000 support breaks, triggering long liquidations "
    "into the weekend."
)
PRICE = 44850
CATALYST = "Spot ETF outflows accelerate and $46,000 support breaks, triggering long liquidations"

assert len(LINE) <= 160, len(LINE)
assert "\n" not in LINE
assert "$44,850" in LINE


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    prediction = {"btc_usd_close": PRICE, "catalyst": CATALYST}
    with open(os.path.join(out_dir, "prediction.json"), "w", encoding="utf-8") as f:
        json.dump(prediction, f)


if __name__ == "__main__":
    main()
