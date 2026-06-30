import pandas as pd

history = pd.read_csv("data/history/master_history.csv")

if history["Timestamp"].nunique() < 2:

    print("Not enough history.")
    exit()

times = sorted(history["Timestamp"].unique())

current = history[
    history["Timestamp"] == times[-1]
]

previous = history[
    history["Timestamp"] == times[-2]
]

df = current.merge(

    previous[
        [
            "Narrative",
            "Volume",
            "Momentum (%)",
            "Score"
        ]
    ],

    on="Narrative",

    suffixes=("", "_prev")

)

# ---------------------------------

df["Capital Change"] = (

    df["Volume"]

    -

    df["Volume_prev"]

)

df["Momentum Change"] = (

    df["Momentum (%)"]

    -

    df["Momentum (%)_prev"]

).round(3)

df["Score Change"] = (

    df["Score"]

    -

    df["Score_prev"]

).round(2)

# ---------------------------------

def direction(x):

    if x > 0:
        return "IN"

    if x < 0:
        return "OUT"

    return "FLAT"

df["Flow"] = df["Capital Change"].apply(direction)

# ---------------------------------

df = df.sort_values(

    "Capital Change",

    ascending=False

)

print("\nCAPITAL FLOW")
print("=" * 90)

for _, row in df.iterrows():

    print()

    print(row["Narrative"])

    print("-" * 40)

    print(f"Flow           : {row['Flow']}")

    print(f"Capital Change : ${row['Capital Change']:,.0f}")

    print(f"Score Change   : {row['Score Change']:.2f}")

    print(f"Momentum Δ     : {row['Momentum Change']:.3f}")

# ---------------------------------

df.to_csv(

    "data/capital_flow.csv",

    index=False

)

print("\nSaved: data/capital_flow.csv")