import pandas as pd

# =====================================================
# Load
# =====================================================

df = pd.read_csv("data/narrative_intelligence.csv")

# =====================================================
# Rotation Score
# =====================================================

def rotation_score(row):

    score = (
        row["Score"] * 0.40 +
        row["Momentum (%)"] * 20 * 0.35 +
        row["Acceleration"] * 20 * 0.25
    )

    return round(min(score, 100), 2)

# =====================================================
# Rotation Status
# =====================================================

def rotation_status(score):

    if score >= 60:
        return "🔥 Emerging"

    if score >= 45:
        return "🚀 Hot"

    if score >= 30:
        return "🟢 Stable"

    if score >= 15:
        return "🟡 Cooling"

    return "🔴 Fading"

# =====================================================
# Capital Flow
# =====================================================

def capital_flow(momentum):

    if momentum >= 2:
        return "Strong Inflow"

    if momentum >= 1:
        return "Inflow"

    if momentum >= 0.5:
        return "Neutral"

    return "Outflow"

# =====================================================
# Trading Signal
# =====================================================

def signal(status):

    if status == "🔥 Emerging":
        return "BUY"

    if status == "🚀 Hot":
        return "BUY"

    if status == "🟢 Stable":
        return "HOLD"

    if status == "🟡 Cooling":
        return "WATCH"

    return "SELL"

# =====================================================
# Build
# =====================================================

rows = []

print("\nNARRATIVE ROTATION")
print("=" * 90)

for _, row in df.iterrows():

    score = rotation_score(row)

    status = rotation_status(score)

    flow = capital_flow(row["Momentum (%)"])

    trade = signal(status)

    rows.append({

        "Narrative": row["Narrative"],
        "Rank": row["Rank"],
        "Score": row["Score"],
        "Momentum (%)": row["Momentum (%)"],
        "Acceleration": row["Acceleration"],
        "Rotation Score": score,
        "Rotation Status": status,
        "Capital Flow": flow,
        "Trading Signal": trade

    })

    print("\n" + "=" * 70)
    print(row["Narrative"])
    print("=" * 70)

    print(f"Rotation Score : {score}")
    print(f"Status         : {status}")
    print(f"Capital Flow   : {flow}")
    print(f"Signal         : {trade}")

rotation = pd.DataFrame(rows)

rotation = rotation.sort_values(
    "Rotation Score",
    ascending=False
)

rotation.to_csv(
    "data/narrative_rotation.csv",
    index=False
)

print("\nSaved: data/narrative_rotation.csv")