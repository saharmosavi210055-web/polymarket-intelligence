import json
import pandas as pd

from app.config.narratives import NARRATIVES
from app.utils.narrative import get_matching_markets


# ===================================
# Load Markets
# ===================================

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

markets = [
    m for m in markets
    if isinstance(m, dict)
]

print("\nTOP MARKET DRIVERS")
print("=" * 90)

rows = []

# ===================================
# Find Top Drivers
# ===================================

for narrative, keywords in NARRATIVES.items():

    matched = get_matching_markets(
        markets,
        keywords
    )

    matched = sorted(
        matched,
        key=lambda m: float(
            m.get("volume24hr", 0) or 0
        ),
        reverse=True
    )

    print(f"\n{narrative}")
    print("-" * 60)

    if not matched:
        print("No markets.")
        continue

    for i, market in enumerate(matched[:10], 1):

        volume24 = float(
            market.get("volume24hr", 0) or 0
        )

        volume = float(
            market.get("volumeNum", 0) or 0
        )

        question = market.get(
            "question",
            ""
        )

        print(f"{i}. {question}")
        print(f"   24h : ${volume24:,.0f}")
        print(f"   Total: ${volume:,.0f}")
        print()

        rows.append({

            "Narrative": narrative,

            "Rank": i,

            "Question": question,

            "24h Volume": round(volume24, 0),

            "Total Volume": round(volume, 0)

        })

# ===================================
# Save CSV
# ===================================

drivers = pd.DataFrame(rows)

drivers.to_csv(
    "data/top_market_drivers.csv",
    index=False
)

print("\nSaved: data/top_market_drivers.csv")