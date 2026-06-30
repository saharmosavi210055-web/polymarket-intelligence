import pandas as pd

ranking = pd.read_csv("data/narrative_ranking.csv")
momentum = pd.read_csv("data/narrative_momentum.csv")
acceleration = pd.read_csv("data/narrative_acceleration.csv")

df = ranking.merge(

    momentum[
        ["Narrative", "Momentum (%)"]
    ],

    on="Narrative"

)

df = df.merge(

    acceleration[
        ["Narrative", "Acceleration"]
    ],

    on="Narrative"

)

# -------------------------------------

signals = []

for _, row in df.iterrows():

    score = row["Score"]
    momentum = row["Momentum (%)"]
    accel = row["Acceleration"]
    volume = row["Volume"]
    markets = row["Markets"]

    opportunity = ""
    confidence = 0

    # ===============================
    # Early Trend
    # ===============================

    if momentum >= 2 and accel >= 1.5 and score < 60:

        opportunity = "EARLY TREND"

        confidence = 95

    # ===============================

    elif score >= 70:

        opportunity = "DOMINANT NARRATIVE"

        confidence = 90

    # ===============================

    elif accel >= 2:

        opportunity = "BREAKOUT"

        confidence = 85

    # ===============================

    elif momentum >= 1 and volume < 100_000_000:

        opportunity = "UNDERVALUED"

        confidence = 80

    # ===============================

    elif markets < 30 and momentum > 1:

        opportunity = "NICHE GROWTH"

        confidence = 75

    # ===============================

    else:

        opportunity = "NORMAL"

        confidence = 50

    signals.append({

        "Narrative": row["Narrative"],

        "Opportunity": opportunity,

        "Confidence": confidence,

        "Score": score,

        "Momentum": momentum,

        "Acceleration": accel,

        "Volume": volume,

        "Markets": markets

    })

# -------------------------------------

signals = pd.DataFrame(signals)

signals = signals.sort_values(

    "Confidence",

    ascending=False

)

print("\nOPPORTUNITY SCANNER")
print("=" * 90)

for _, row in signals.iterrows():

    print()

    print(row["Narrative"])

    print("-" * 45)

    print(f"Opportunity : {row['Opportunity']}")

    print(f"Confidence  : {row['Confidence']}%")

    print(f"Score       : {row['Score']:.2f}")

    print(f"Momentum    : {row['Momentum']:.2f}%")

    print(f"Acceleration: {row['Acceleration']:.2f}x")

signals.to_csv(

    "data/opportunity_scanner.csv",

    index=False

)

print("\nSaved: data/opportunity_scanner.csv")