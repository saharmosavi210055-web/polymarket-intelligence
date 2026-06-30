import pandas as pd

# =====================================================
# Load Data
# =====================================================

df = pd.read_csv("data/narrative_intelligence.csv")

print("\nNARRATIVE FORECAST")
print("=" * 90)

rows = []

for _, row in df.iterrows():

    score = row["Score"]
    momentum = row["Momentum (%)"]
    acceleration = row["Acceleration"]
    confidence = row["Confidence"]

    # ==========================================
    # Prediction
    # ==========================================

    if score >= 70 and momentum >= 2 and acceleration >= 1.5:

        prediction = "Strong Growth"

    elif score >= 50 and momentum >= 1:

        prediction = "Growth"

    elif score >= 30:

        prediction = "Stable"

    else:

        prediction = "Weak"

    # ==========================================
    # Probability
    # ==========================================

    probability = min(

        100,

        round(

            score * 0.45 +

            momentum * 15 +

            acceleration * 12 +

            confidence * 0.28,

            1

        )

    )

    # ==========================================
    # Time Horizon
    # ==========================================

    if acceleration >= 2:

        horizon = "24 Hours"

    elif acceleration >= 1:

        horizon = "2-3 Days"

    else:

        horizon = "1 Week"

    # ==========================================
    # Print
    # ==========================================

    print()

    print("=" * 70)
    print(row["Narrative"])
    print("=" * 70)

    print(f"Prediction : {prediction}")
    print(f"Probability: {probability}%")
    print(f"Horizon    : {horizon}")

    rows.append({

        "Narrative": row["Narrative"],

        "Prediction": prediction,

        "Probability": probability,

        "Horizon": horizon

    })

# =====================================================
# Save
# =====================================================

forecast = pd.DataFrame(rows)

forecast.to_csv(

    "data/narrative_forecast.csv",

    index=False

)

print()

print("Saved: data/narrative_forecast.csv")