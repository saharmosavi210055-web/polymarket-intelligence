import pandas as pd
from pathlib import Path

HISTORY = Path("data/history/master_history.csv")

if not HISTORY.exists():
    print("No history available.")
    exit()

df = pd.read_csv(HISTORY)

# آخرین Snapshot
latest_time = df["Timestamp"].max()

latest = df[df["Timestamp"] == latest_time].copy()

# اگر فقط یک Snapshot داریم
if df["Timestamp"].nunique() < 2:

    latest["Previous Rank"] = latest["Rank"]
    latest["Rank Change"] = 0

    latest["Previous Score"] = latest["Score"]
    latest["Score Change"] = 0

    latest["Previous Momentum"] = latest["Momentum (%)"]
    latest["Momentum Change"] = 0

    latest["Trend"] = "NEW"

else:

    previous_time = sorted(df["Timestamp"].unique())[-2]

    previous = df[df["Timestamp"] == previous_time].copy()

    merged = latest.merge(

        previous[
            [
                "Narrative",
                "Rank",
                "Score",
                "Momentum (%)"
            ]
        ],

        on="Narrative",

        suffixes=("", "_prev"),

        how="left"

    )

    merged["Previous Rank"] = merged["Rank_prev"]

    merged["Rank Change"] = (
        merged["Rank_prev"] - merged["Rank"]
    )

    merged["Previous Score"] = merged["Score_prev"]

    merged["Score Change"] = (
        merged["Score"] - merged["Score_prev"]
    ).round(2)

    merged["Previous Momentum"] = merged["Momentum (%)_prev"]

    merged["Momentum Change"] = (
        merged["Momentum (%)"] -
        merged["Momentum (%)_prev"]
    ).round(3)

    def classify(row):

        if row["Score Change"] > 5:
            return "Strong Up"

        if row["Score Change"] > 1:
            return "Up"

        if row["Score Change"] < -5:
            return "Strong Down"

        if row["Score Change"] < -1:
            return "Down"

        return "Flat"

    merged["Trend"] = merged.apply(
        classify,
        axis=1
    )

    latest = merged

# -------------------------------

latest = latest.sort_values(
    "Score",
    ascending=False
)

print("\nTREND ENGINE")
print("=" * 90)

for _, row in latest.iterrows():

    print()

    print(row["Narrative"])

    print("-" * 40)

    print(f"Rank        : {row['Rank']}")

    print(f"Rank Δ      : {row['Rank Change']}")

    print(f"Score       : {row['Score']:.2f}")

    print(f"Score Δ     : {row['Score Change']:.2f}")

    print(f"Momentum Δ  : {row['Momentum Change']:.3f}")

    print(f"Trend       : {row['Trend']}")

# Save

latest.to_csv(
    "data/narrative_trends.csv",
    index=False
)

print("\nSaved: data/narrative_trends.csv")