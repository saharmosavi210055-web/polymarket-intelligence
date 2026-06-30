import pandas as pd

# =====================================================
# Load
# =====================================================

intel = pd.read_csv(
    "data/narrative_intelligence.csv"
)

rotation = pd.read_csv(
    "data/capital_rotation.csv"
)

# =====================================================
# Helpers
# =====================================================

avg_score = intel["Score"].mean()

avg_momentum = intel["Momentum (%)"].mean()

avg_accel = intel["Acceleration"].mean()

leaders = len(
    rotation[
        rotation["Leadership"] == "Leader"
    ]
)

inflow = len(
    rotation[
        rotation["Capital Flow"].str.contains("IN")
    ]
)

# =====================================================
# Breadth
# =====================================================

breadth = (
    intel["Momentum (%)"] > 1
).sum() / len(intel)

breadth *= 100

# =====================================================
# Regime
# =====================================================

if (
    avg_score > 45
    and avg_momentum > 1.5
    and avg_accel > 1.2
):

    regime = "Risk ON"

elif (
    avg_score > 35
):

    regime = "Neutral"

else:

    regime = "Risk OFF"

# =====================================================
# Confidence
# =====================================================

confidence = (

    avg_score * 0.45

    +

    avg_momentum * 15

    +

    avg_accel * 10

)

confidence = min(
    round(confidence,1),
    100
)

# =====================================================
# Capital Flow
# =====================================================

incoming = rotation.sort_values(
    "Rotation Index",
    ascending=False
).head(5)

outgoing = rotation.sort_values(
    "Rotation Index"
).head(5)

# =====================================================
# Breadth Class
# =====================================================

if breadth >= 70:

    breadth_class = "Strong"

elif breadth >= 45:

    breadth_class = "Moderate"

else:

    breadth_class = "Weak"

# =====================================================
# Console
# =====================================================

print()

print("="*80)
print("MARKET REGIME")
print("="*80)

print()

print(f"Regime          : {regime}")

print(f"Confidence      : {confidence}%")

print(f"Market Breadth  : {breadth_class}")

print(f"Breadth         : {breadth:.1f}%")

print(f"Average Score   : {avg_score:.2f}")

print(f"Momentum Avg    : {avg_momentum:.2f}%")

print(f"Acceleration    : {avg_accel:.2f}")

print()

print("Incoming Capital")
print("-"*40)

for n in incoming["Narrative"]:

    print("↑", n)

print()

print("Outgoing Capital")
print("-"*40)

for n in outgoing["Narrative"]:

    print("↓", n)

# =====================================================
# Save
# =====================================================

pd.DataFrame([{

    "Regime": regime,

    "Confidence": confidence,

    "Average Score": avg_score,

    "Average Momentum": avg_momentum,

    "Average Acceleration": avg_accel,

    "Breadth": breadth,

    "Breadth Class": breadth_class,

    "Leaders": leaders,

    "Capital In Narratives":
        ", ".join(incoming["Narrative"]),

    "Capital Out Narratives":
        ", ".join(outgoing["Narrative"])

}]).to_csv(

    "data/market_regime.csv",

    index=False

)

print()

print("Saved: data/market_regime.csv")