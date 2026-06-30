import pandas as pd

# ======================================================
# Load
# ======================================================

ranking = pd.read_csv("data/narrative_ranking.csv")
momentum = pd.read_csv("data/narrative_momentum.csv")
acceleration = pd.read_csv("data/narrative_acceleration.csv")

# ======================================================
# Merge
# ======================================================

df = ranking.merge(

    momentum[["Narrative", "Momentum (%)"]],

    on="Narrative",

    how="left"

)

df = df.merge(

    acceleration[["Narrative", "Acceleration"]],

    on="Narrative",

    how="left"

)

# ======================================================
# Money Flow
# ======================================================

rows = []

print("\nMONEY FLOW")
print("=" * 90)

for _, row in df.iterrows():

    flow_score = (

        row["Momentum (%)"] * 0.6 +

        row["Acceleration"] * 0.4

    )

    # ------------------------------

    if flow_score >= 3:

        direction = "Strong Inflow"

    elif flow_score >= 2:

        direction = "Inflow"

    elif flow_score >= 1:

        direction = "Neutral"

    else:

        direction = "Outflow"

    # ------------------------------

    strength = min(

        round(flow_score * 25, 1),

        100

    )

    # ------------------------------

    print()

    print("=" * 60)

    print(row["Narrative"])

    print("=" * 60)

    print(f"Flow Score : {flow_score:.2f}")

    print(f"Direction  : {direction}")

    print(f"Strength   : {strength}%")

    rows.append({

        "Narrative": row["Narrative"],

        "Flow Score": round(flow_score,2),

        "Direction": direction,

        "Strength": strength

    })

# ======================================================
# Save
# ======================================================

flow = pd.DataFrame(rows)

flow.to_csv(

    "data/money_flow.csv",

    index=False

)

print()

print("Saved: data/money_flow.csv")