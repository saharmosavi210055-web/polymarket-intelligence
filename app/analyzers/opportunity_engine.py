import pandas as pd

# =====================================================
# LOAD
# =====================================================

df = pd.read_csv("data/narrative_leaderboard.csv")

# =====================================================
# Opportunity Score
# =====================================================

df["Opportunity Score"] = (

    df["Final Score"] * 0.35 +

    df["Early Trend Score"] * 0.25 +

    df["Confidence"] * 0.20 +

    df["Rotation Index"] * 0.20

)

# =====================================================
# Category
# =====================================================

def category(row):

    if row["Stage"] == "Breakout" and row["Capital Flow"] == "Strong Inflow":
        return "🔥 Explosive"

    if row["Signal"] == "Strong Buy":
        return "🚀 Buy Now"

    if row["Signal"] == "Buy":
        return "🟢 Opportunity"

    if row["Signal"] == "Watch":
        return "🟡 Watchlist"

    return "🔴 Avoid"

df["Opportunity"] = df.apply(category, axis=1)

# =====================================================
# Risk
# =====================================================

def risk(row):

    if row["Confidence"] >= 70:
        return "Low"

    if row["Confidence"] >= 45:
        return "Medium"

    return "High"

df["Risk"] = df.apply(risk, axis=1)

# =====================================================
# Conviction
# =====================================================

def conviction(score):

    if score >= 120:
        return "★★★★★"

    if score >= 90:
        return "★★★★☆"

    if score >= 70:
        return "★★★☆☆"

    if score >= 50:
        return "★★☆☆☆"

    return "★☆☆☆☆"

df["Conviction"] = df["Opportunity Score"].apply(conviction)

# =====================================================
# SORT
# =====================================================

df = df.sort_values(
    "Opportunity Score",
    ascending=False
).reset_index(drop=True)

# =====================================================
# PRINT
# =====================================================

print()
print("=" * 100)
print("OPPORTUNITY ENGINE")
print("=" * 100)

for _, row in df.iterrows():

    print()
    print("=" * 70)
    print(row["Narrative"])
    print("=" * 70)

    print(f"Opportunity Score : {row['Opportunity Score']:.2f}")
    print(f"Category          : {row['Opportunity']}")
    print(f"Risk              : {row['Risk']}")
    print(f"Conviction        : {row['Conviction']}")
    print(f"Signal            : {row['Signal']}")
    print(f"Stage             : {row['Stage']}")
    print(f"Capital Flow      : {row['Capital Flow']}")

# =====================================================
# SAVE
# =====================================================

df.to_csv(
    "data/opportunity_engine.csv",
    index=False
)

print()
print("Saved: data/opportunity_engine.csv")