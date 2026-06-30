import pandas as pd

# =====================================================
# LOAD ONLY REQUIRED COLUMNS
# =====================================================

leaderboard = pd.read_csv(
    "data/narrative_leaderboard.csv"
)[[
    "Narrative",
    "Rating",
    "Final Score",
    "Confidence",
    "Trend",
    "Stage",
    "Signal"
]]

rotation = pd.read_csv(
    "data/capital_rotation.csv"
)[[
    "Narrative",
    "Rotation Index",
    "Rotation State",
    "Capital Flow",
    "Leadership"
]]

alpha = pd.read_csv(
    "data/alpha_scanner.csv"
)[[
    "Narrative",
    "Alpha",
    "Alpha Score",
    "Surprise"
]]

regime = pd.read_csv(
    "data/market_regime.csv"
)

# =====================================================
# MERGE
# =====================================================

dashboard = leaderboard.merge(
    rotation,
    on="Narrative",
    how="left"
)

dashboard = dashboard.merge(
    alpha,
    on="Narrative",
    how="left"
)

# =====================================================
# MASTER SCORE
# =====================================================

def master_score(row):

    score = 0

    # Rating
    rating = {
        "AAA": 5,
        "AA": 4,
        "A": 3,
        "BBB": 2,
        "BB": 1,
        "B": 0
    }

    score += rating.get(row["Rating"], 0)

    # Alpha
    alpha = {
        "🔥 Alpha": 3,
        "🟢 Early": 2,
        "🟡 Watch": 1,
        "⚪ None": 0
    }

    score += alpha.get(row["Alpha"], 0)

    # Capital Flow
    flow = str(row["Capital Flow"])

    if "Strong Inflow" in flow:
        score += 3

    elif "Inflow" in flow:
        score += 2

    elif "Neutral" in flow:
        score += 1

    # Stage

    if row["Stage"] == "Breakout":
        score += 3

    elif row["Stage"] == "Emerging":
        score += 2

    elif row["Stage"] == "Building":
        score += 1

    return score

dashboard["Master Score"] = dashboard.apply(
    master_score,
    axis=1
)

# =====================================================
# SORT
# =====================================================

dashboard = dashboard.sort_values(
    "Master Score",
    ascending=False
).reset_index(drop=True)

dashboard["Master Rank"] = range(
    1,
    len(dashboard) + 1
)

# =====================================================
# PRINT
# =====================================================

print()
print("=" * 100)
print("MASTER INTELLIGENCE DASHBOARD")
print("=" * 100)

print()
print(f"Market Regime : {regime.iloc[0]['Regime']}")
print(f"Confidence    : {regime.iloc[0]['Confidence']:.1f}%")
print(f"Breadth       : {regime.iloc[0]['Breadth']:.1f}%")

for _, row in dashboard.iterrows():

    print()
    print("=" * 70)
    print(f"#{row['Master Rank']}  {row['Narrative']}")
    print("=" * 70)

    print(f"Master Score : {row['Master Score']}")
    print(f"Rating       : {row['Rating']}")
    print(f"Alpha        : {row['Alpha']}")
    print(f"Trend        : {row['Trend']}")
    print(f"Stage        : {row['Stage']}")
    print(f"Signal       : {row['Signal']}")
    print(f"Capital Flow : {row['Capital Flow']}")
    print(f"Leadership   : {row['Leadership']}")
    print(f"Confidence   : {row['Confidence']:.1f}")

# =====================================================
# SAVE
# =====================================================

dashboard.to_csv(
    "data/master_dashboard.csv",
    index=False
)

print()
print("Saved: data/master_dashboard.csv")