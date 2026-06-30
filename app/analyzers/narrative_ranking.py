import pandas as pd

# ==========================================
# Load Data
# ==========================================

momentum = pd.read_csv("data/narrative_momentum.csv")
acceleration = pd.read_csv("data/narrative_acceleration.csv")
heatmap = pd.read_csv("data/narrative_heatmap.csv")

# ==========================================
# Merge
# ==========================================

df = momentum.merge(
    acceleration[["Narrative", "Acceleration"]],
    on="Narrative",
    how="inner"
)

df = df.merge(
    heatmap[["Narrative", "Volume", "Markets"]],
    on="Narrative",
    how="left",
    suffixes=("", "_heatmap")
)

# اگر ستون‌های تکراری ایجاد شدند
if "Volume_heatmap" in df.columns:
    df["Volume"] = df["Volume_heatmap"]
    df.drop(columns=["Volume_heatmap"], inplace=True)

if "Markets_heatmap" in df.columns:
    df["Markets"] = df["Markets_heatmap"]
    df.drop(columns=["Markets_heatmap"], inplace=True)

# پاک کردن ستون‌های اضافه (در صورت وجود)
for col in [
    "Volume_x",
    "Volume_y",
    "Markets_x",
    "Markets_y"
]:
    if col in df.columns:
        df.drop(columns=col, inplace=True)

# ==========================================
# Normalize Scores
# ==========================================

df["Momentum Score"] = (
    df["Momentum (%)"] /
    df["Momentum (%)"].max()
)

df["Acceleration Score"] = (
    df["Acceleration"] /
    df["Acceleration"].max()
)

df["Volume Score"] = (
    df["Volume"] /
    df["Volume"].max()
)

df["Market Score"] = (
    df["Markets"] /
    df["Markets"].max()
)

# ==========================================
# Composite Score
# ==========================================

df["Score"] = (

    df["Momentum Score"] * 0.40 +

    df["Acceleration Score"] * 0.30 +

    df["Volume Score"] * 0.20 +

    df["Market Score"] * 0.10

) * 100

df["Score"] = df["Score"].round(2)

# ==========================================
# Ranking
# ==========================================

df = df.sort_values(
    by="Score",
    ascending=False
).reset_index(drop=True)

df["Rank"] = df.index + 1

# ==========================================
# Final Columns
# ==========================================

df = df[
    [
        "Rank",
        "Narrative",
        "Score",
        "Momentum (%)",
        "Acceleration",
        "Volume",
        "Markets"
    ]
]

# ==========================================
# Save
# ==========================================

df.to_csv(
    "data/narrative_ranking.csv",
    index=False
)

# ==========================================
# Print
# ==========================================

print("\nNARRATIVE RANKING")
print("=" * 80)

for _, row in df.iterrows():

    print(
        f"{int(row['Rank']):>2}. "
        f"{row['Narrative']:<20}"
        f" Score: {row['Score']:>6.2f}"
    )

print("\nSaved: data/narrative_ranking.csv")