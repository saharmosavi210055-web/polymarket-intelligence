import pandas as pd
import numpy as np

# =====================================================
# Load Data
# =====================================================

ranking = pd.read_csv("data/narrative_ranking.csv")

momentum = pd.read_csv(
    "data/narrative_momentum.csv"
)

acceleration = pd.read_csv(
    "data/narrative_acceleration.csv"
)

capital = pd.read_csv(
    "data/capital_flow.csv"
)

trend = pd.read_csv(
    "data/narrative_trends.csv"
)

opportunity = pd.read_csv(
    "data/opportunity_scanner.csv"
)

# =====================================================
# Merge
# =====================================================

df = ranking.copy()

df = df.merge(
    momentum[["Narrative", "Momentum (%)"]],
    on="Narrative"
)

df = df.merge(
    acceleration[["Narrative", "Acceleration"]],
    on="Narrative"
)

df = df.merge(
    capital[
        [
            "Narrative",
            "Capital Change",
            "Score Change"
        ]
    ],
    on="Narrative"
)

df = df.merge(
    trend[
        [
            "Narrative",
            "Trend"
        ]
    ],
    on="Narrative"
)

df = df.merge(
    opportunity[
        [
            "Narrative",
            "Confidence"
        ]
    ],
    on="Narrative"
)

# =====================================================
# Normalize
# =====================================================

def normalize(series):

    mn = series.min()
    mx = series.max()

    if mx == mn:
        return pd.Series(
            [50] * len(series)
        )

    return (
        (series - mn)
        /
        (mx - mn)
    ) * 100


df["MomentumScore"] = normalize(
    df["Momentum (%)"]
)

df["AccelerationScore"] = normalize(
    df["Acceleration"]
)

df["CapitalScore"] = normalize(
    df["Capital Change"]
)

# =====================================================
# Trend Score
# =====================================================

trend_map = {

    "Strong Up":100,

    "Up":80,

    "Flat":50,

    "Down":20,

    "Strong Down":0,

    "NEW":60

}

df["TrendScore"] = df["Trend"].map(
    trend_map
).fillna(50)

# =====================================================
# Expected Score
# =====================================================

df["Expected Score"] = (

      df["Score"]*0.35

    + df["MomentumScore"]*0.20

    + df["AccelerationScore"]*0.15

    + df["CapitalScore"]*0.10

    + df["TrendScore"]*0.10

    + df["Confidence"]*0.10

)

df["Expected Score"] = df[
    "Expected Score"
].round(2)

# =====================================================
# Forecast
# =====================================================

def forecast(score):

    if score >= 80:
        return "Strong Growth"

    if score >= 60:
        return "Growth"

    if score >= 40:
        return "Stable"

    if score >= 20:
        return "Weak"

    return "Declining"

# =====================================================
# Risk
# =====================================================

def risk(row):

    if (
        row["Acceleration"] >= 2
        and
        row["Momentum (%)"] < 1
    ):
        return "High"

    if row["Trend"] in [
        "Strong Down",
        "Down"
    ]:
        return "High"

    if row["Expected Score"] >= 70:
        return "Low"

    return "Medium"

# =====================================================
# Confidence
# =====================================================

def confidence(row):

    score = (

        row["MomentumScore"]*0.30

        +

        row["AccelerationScore"]*0.20

        +

        row["TrendScore"]*0.20

        +

        row["CapitalScore"]*0.15

        +

        row["Confidence"]*0.15

    )

    return round(score,1)

# =====================================================
# Output
# =====================================================

rows = []

print("\nNARRATIVE FORECAST V2")
print("="*90)

for _, row in df.iterrows():

    fc = forecast(
        row["Expected Score"]
    )

    rk = risk(row)

    conf = confidence(row)

    rows.append({

        "Narrative":row["Narrative"],

        "Forecast":fc,

        "Confidence":conf,

        "Risk":rk,

        "Expected Score":row["Expected Score"]

    })

    print()

    print(row["Narrative"])

    print("-"*40)

    print(
        f"Expected Score : {row['Expected Score']:.2f}"
    )

    print(
        f"Forecast       : {fc}"
    )

    print(
        f"Confidence     : {conf}%"
    )

    print(
        f"Risk           : {rk}"
    )

forecast_df = pd.DataFrame(rows)

forecast_df = forecast_df.sort_values(

    "Expected Score",

    ascending=False

)

forecast_df.to_csv(

    "data/narrative_forecast_v2.csv",

    index=False

)

print("\nSaved: data/narrative_forecast_v2.csv")