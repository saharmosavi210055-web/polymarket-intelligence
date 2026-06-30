import pandas as pd
from pathlib import Path
from datetime import datetime

DATA = Path("data")

CURRENT = DATA / "intelligence.csv"
HISTORY = DATA / "history_summary.csv"

# ============================================
# Load Current Intelligence
# ============================================

current = pd.read_csv(CURRENT)

current = current[
    [
        "Narrative",
        "Rank",
        "Score",
        "Forecast",
        "Confidence",
        "Risk",
        "Master Score",
        "Final Rating",
    ]
].copy()

# ============================================
# First Run
# ============================================

if not HISTORY.exists():

    current["Previous Rank"] = current["Rank"]
    current["Previous Score"] = current["Score"]

else:

    old = pd.read_csv(HISTORY)

    old = old[
        [
            "Narrative",
            "Rank",
            "Score",
        ]
    ]

    old.columns = [
        "Narrative",
        "Previous Rank",
        "Previous Score",
    ]

    current = current.merge(
        old,
        on="Narrative",
        how="left",
    )

# ============================================
# Fill Missing
# ============================================

current["Previous Rank"] = current["Previous Rank"].fillna(current["Rank"])
current["Previous Score"] = current["Previous Score"].fillna(current["Score"])

# ============================================
# Changes
# ============================================

current["Rank Change"] = (
    current["Previous Rank"] - current["Rank"]
).astype(int)

current["Score Change"] = (
    current["Score"] - current["Previous Score"]
).round(2)

# ============================================
# Trend
# ============================================

def trend(x):

    if x > 0:
        return "Improving"

    if x < 0:
        return "Declining"

    return "Stable"

current["Trend"] = current["Rank Change"].apply(trend)

# ============================================
# Timestamp
# ============================================

current["Updated"] = datetime.now().strftime("%Y-%m-%d %H:%M")

# ============================================
# Save
# ============================================

current.to_csv(
    HISTORY,
    index=False,
)

print("\nHISTORY ENGINE")
print("=" * 40)
print(current.head())
print("\nSaved:")
print(HISTORY)