import pandas as pd

# =====================================================
# Load Intelligence
# =====================================================

df = pd.read_csv("data/narrative_intelligence.csv")

# =====================================================
# Generate Signals
# =====================================================

signals = []

print("\nNARRATIVE SIGNALS")
print("=" * 90)

for _, row in df.iterrows():

    score = row["Score"]
    trend = row["Trend"]
    risk = row["Risk"]
    confidence = row["Confidence"]
    alert = row["Alert"]

    # -----------------------------------
    # Signal
    # -----------------------------------

    if trend == "Strong Bullish" and confidence >= 80:
        signal = "STRONG BUY"

    elif trend == "Bullish":
        signal = "BUY"

    elif trend == "Neutral":
        signal = "HOLD"

    else:
        signal = "SELL"

    # -----------------------------------
    # Priority
    # -----------------------------------

    if score >= 70:
        priority = "Critical"

    elif score >= 50:
        priority = "High"

    elif score >= 30:
        priority = "Medium"

    else:
        priority = "Low"

    # -----------------------------------
    # Position Size
    # -----------------------------------

    if confidence >= 85:
        position = "Large"

    elif confidence >= 70:
        position = "Medium"

    else:
        position = "Small"

    # -----------------------------------
    # Output
    # -----------------------------------

    print()

    print("=" * 70)
    print(row["Narrative"])
    print("=" * 70)

    print(f"Signal      : {signal}")
    print(f"Priority    : {priority}")
    print(f"Position    : {position}")
    print(f"Confidence  : {confidence:.1f}")
    print(f"Alert       : {alert}")

    signals.append({

        "Narrative": row["Narrative"],

        "Signal": signal,

        "Priority": priority,

        "Position": position,

        "Confidence": confidence,

        "Alert": alert

    })

# =====================================================
# Save
# =====================================================

signals = pd.DataFrame(signals)

signals.to_csv(
    "data/narrative_signals.csv",
    index=False
)

print()
print("Saved: data/narrative_signals.csv")