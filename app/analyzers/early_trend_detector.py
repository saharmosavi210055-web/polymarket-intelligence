import pandas as pd

# =====================================================
# Load
# =====================================================

df = pd.read_csv("data/narrative_intelligence.csv")

# =====================================================
# Early Trend Score
# =====================================================

df["Early Trend Score"] = (

    df["Momentum (%)"] * 0.45 +

    df["Acceleration"] * 20 +

    df["Confidence"] * 0.35 +

    df["Score"] * 0.20

)

# =====================================================
# Stage
# =====================================================

def stage(row):

    if row["Momentum (%)"] >= 2.5 and row["Acceleration"] >= 2:
        return "Breakout"

    if row["Momentum (%)"] >= 1.5 and row["Acceleration"] >= 1.4:
        return "Emerging"

    if row["Momentum (%)"] >= 0.8:
        return "Building"

    return "Weak"

df["Stage"] = df.apply(stage, axis=1)

# =====================================================
# Signal
# =====================================================

def signal(score):

    if score >= 70:
        return "Strong Buy"

    if score >= 55:
        return "Buy"

    if score >= 40:
        return "Watch"

    return "Ignore"

df["Signal"] = df["Early Trend Score"].apply(signal)

# =====================================================
# Sort
# =====================================================

df = df.sort_values(
    "Early Trend Score",
    ascending=False
)

# =====================================================
# Console
# =====================================================

print()
print("="*90)
print("EARLY TREND DETECTOR")
print("="*90)

for _, row in df.iterrows():

    print()

    print("="*60)
    print(row["Narrative"])
    print("="*60)

    print(f"Trend Score : {row['Early Trend Score']:.1f}")
    print(f"Stage       : {row['Stage']}")
    print(f"Signal      : {row['Signal']}")
    print(f"Momentum    : {row['Momentum (%)']:.2f}%")
    print(f"Acceleration: {row['Acceleration']:.2f}x")
    print(f"Confidence  : {row['Confidence']:.1f}")

# =====================================================
# Save
# =====================================================

df.to_csv(
    "data/early_trends.csv",
    index=False
)

print()
print("Saved: data/early_trends.csv")