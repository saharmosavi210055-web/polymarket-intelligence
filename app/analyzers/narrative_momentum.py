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
# Calculate Momentum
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

    momentum = (
        total_24h / total_volume * 100
        if total_volume > 0
        else 0
    )

    rows.append({

        "Narrative": narrative,

        "Markets": len(matched),

        "Volume": total_volume,

        "24h Volume": total_24h,

        "Momentum (%)": round(momentum, 3)

    })

# ===================================
# Ranking
# ===================================

df = pd.DataFrame(rows)

df = df.sort_values(
    "Momentum (%)",
    ascending=False
)

# ===================================
# Save CSV
# ===================================

df.to_csv(
    "data/narrative_momentum.csv",
    index=False
)

# ===================================
# Print
# ===================================

print("\nNARRATIVE MOMENTUM")
print("=" * 70)

for _, row in df.iterrows():

    print(f"\n{row['Narrative']}")
    print("-" * 40)
    print(f"Markets : {int(row['Markets'])}")
    print(f"Volume  : ${row['Volume']:,.0f}")
    print(f"24h Vol : ${row['24h Volume']:,.0f}")
    print(f"Momentum: {row['Momentum (%)']:.3f}%")

print("\nSaved: data/narrative_momentum.csv")