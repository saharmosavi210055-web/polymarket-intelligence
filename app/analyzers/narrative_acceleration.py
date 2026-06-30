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

# ===================================
# Calculate Acceleration
# ===================================

rows = []

for narrative, keywords in NARRATIVES.items():

    matched = get_matching_markets(
        markets,
        keywords
    )

    total_volume = sum(
        float(m.get("volumeNum", 0) or 0)
        for m in matched
    )

    total_24h = sum(
        float(m.get("volume24hr", 0) or 0)
        for m in matched
    )

    total_1wk = sum(
        float(m.get("volume1wk", 0) or 0)
        for m in matched
    )

    weekly_avg = (
        total_1wk / 7
        if total_1wk > 0
        else 0
    )

    acceleration = (
        total_24h / weekly_avg
        if weekly_avg > 0
        else 0
    )

    rows.append({

        "Narrative": narrative,

        "Markets": len(matched),

        "Volume": total_volume,

        "24h Volume": total_24h,

        "1wk Volume": total_1wk,

        "Acceleration": round(acceleration, 2)

    })

# ===================================
# Ranking
# ===================================

df = pd.DataFrame(rows)

df = df.sort_values(
    "Acceleration",
    ascending=False
)

# ===================================
# Save
# ===================================

df.to_csv(
    "data/narrative_acceleration.csv",
    index=False
)

# ===================================
# Print
# ===================================

print("\nNARRATIVE ACCELERATION")
print("=" * 80)

for _, row in df.iterrows():

    print(f"\n{row['Narrative']}")
    print("-" * 40)
    print(f"Markets      : {int(row['Markets'])}")
    print(f"24h Volume   : ${row['24h Volume']:,.0f}")
    print(f"1wk Volume   : ${row['1wk Volume']:,.0f}")
    print(f"Acceleration : {row['Acceleration']:.2f}x")

print("\nSaved: data/narrative_acceleration.csv")