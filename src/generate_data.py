"""Generate a marketing-budget allocation problem.

A set of channels (search, social, video, email, display, ...) each have a
cost-per-unit, an expected return-per-unit, and a max sensible spend (saturation
cap). We must allocate a fixed total budget across channels to maximize total
expected return, subject to per-channel caps and a couple of policy
constraints. The instance is written to data/channels.csv.
"""
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "data" / "channels.csv"
SEED = 19
RNG = np.random.default_rng(SEED)
CHANNELS = ["search", "social", "video", "email", "display", "affiliate",
            "podcast", "influencer"]
TOTAL_BUDGET = 100_000.0


def main():
    n = len(CHANNELS)
    roi = RNG.uniform(1.1, 2.6, n).round(3)          # return per $ spent
    cap = RNG.uniform(8_000, 40_000, n).round(0)     # max useful spend
    min_spend = np.where(RNG.random(n) < 0.4,
                         RNG.uniform(2_000, 6_000, n), 0).round(0)
    df = pd.DataFrame({
        "channel": CHANNELS,
        "roi": roi,
        "max_spend": cap,
        "min_spend": min_spend,
    })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Wrote {n} channels to {OUT}  "
          f"(total budget ${TOTAL_BUDGET:,.0f}, "
          f"sum of caps ${cap.sum():,.0f})")


if __name__ == "__main__":
    main()
