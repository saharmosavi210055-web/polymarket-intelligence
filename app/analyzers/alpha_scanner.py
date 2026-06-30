import pandas as pd

# =====================================================
# LOAD
# =====================================================

df = pd.read_csv("data/opportunity_engine.csv")

# =====================================================
# Alpha Score
# =====================================================

df["Alpha Score"] = (

    df["Momentum (%)"] * 30 +

    df["Acceleration"] * 20 +

    df["Confidence"] * 0.5 +

    df["Early Trend Score"] * 0.3

)

# =====================================================
# Detect Alpha
# =====================================================

def alpha(row):

    if (
        row["Momentum (%)"] >= 2
        and
        row["Acceleration"] >= 1.5
        and
        row["Confidence"] >= 40
    ):
        return "🔥 Alpha"

    if (
        row["Momentum (%)"] >= 1
        and
        row["Acceleration"] >= 1.2
    ):
        return "🟢 Early"

    if row["Momentum (%)"] >= 0.5:
        return "🟡 Watch"

    return "⚪ None"

df["Alpha"] = df.apply(alpha, axis=1)

# =====================================================
# Surprise Factor
# =====================================================

df["Surprise"] = (

    df["Acceleration"] *

    df["Momentum (%)"]

)

# =====================================================
# SORT
# =====================================================

df = df.sort_values(

    "Alpha Score",

    ascending=False

).reset_index(drop=True)

# =====================================================
# PRINT
# =====================================================

print()

print("=" * 100)

print("ALPHA SCANNER")

print("=" * 100)

for _, row in df.iterrows():

    print()

    print("=" * 70)

    print(row["Narrative"])

    print("=" * 70)

    print(f"Alpha Score : {row['Alpha Score']:.2f}")

    print(f"Alpha       : {row['Alpha']}")

    print(f"Momentum    : {row['Momentum (%)']:.2f}%")

    print(f"Acceleration: {row['Acceleration']:.2f}x")

    print(f"Confidence  : {row['Confidence']:.1f}")

    print(f"Surprise    : {row['Surprise']:.2f}")

# =====================================================
# SAVE
# =====================================================

df.to_csv(

    "data/alpha_scanner.csv",

    index=False

)

print()

print("Saved: data/alpha_scanner.csv")