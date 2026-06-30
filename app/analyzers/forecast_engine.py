import pandas as pd
from pathlib import Path

from app.core.normalization import minmax

DATA = Path("data")


def load(name):
    file = DATA / name
    if file.exists():
        return pd.read_csv(file)
    return pd.DataFrame()


# ==========================================================
# Load
# ==========================================================

ranking = load("narrative_ranking.csv")
momentum = load("narrative_momentum.csv")
acceleration = load("narrative_acceleration.csv")
rotation = load("capital_rotation.csv")

df = ranking.copy()

# ==========================================================
# Merge Momentum
# ==========================================================

if not momentum.empty:

    df = df.merge(

        momentum[
            ["Narrative", "Momentum (%)"]
        ],

        on="Narrative",

        how="left",

        suffixes=("", "_m"),

    )

# ==========================================================
# Merge Acceleration
# ==========================================================

if not acceleration.empty:

    df = df.merge(

        acceleration[
            ["Narrative", "Acceleration"]
        ],

        on="Narrative",

        how="left",

        suffixes=("", "_a"),

    )

# ==========================================================
# Merge Rotation
# ==========================================================

if not rotation.empty:

    rotation_col = None

    if "Rotation Index" in rotation.columns:

        rotation_col = "Rotation Index"

    else:

        for c in rotation.columns:

            if "Rotation" in c:

                rotation_col = c

                break

    if rotation_col:

        df = df.merge(

            rotation[
                ["Narrative", rotation_col]
            ],

            on="Narrative",

            how="left",

        )

        df.rename(

            columns={
                rotation_col: "Rotation"
            },

            inplace=True,

        )

else:

    df["Rotation"] = 0


# ==========================================================
# Resolve duplicated columns
# ==========================================================

def resolve(name):

    if name in df.columns:
        return name

    for c in df.columns:

        if c.startswith(name):

            return c

    raise KeyError(name)


score_col = resolve("Score")
momentum_col = resolve("Momentum (%)")
acceleration_col = resolve("Acceleration")

df.fillna(0, inplace=True)

# ==========================================================
# Normalize Everything
# ==========================================================

df["Score N"] = minmax(df[score_col])

df["Momentum N"] = minmax(df[momentum_col])

df["Acceleration N"] = minmax(df[acceleration_col])

df["Rotation N"] = minmax(df["Rotation"])

# ==========================================================
# Forecast Score (0-100)
# ==========================================================

df["Forecast Score"] = (

      df["Score N"] * 35

    + df["Momentum N"] * 25

    + df["Acceleration N"] * 20

    + df["Rotation N"] * 20

).round(2)

# ==========================================================
# Forecast Label
# ==========================================================

df["Forecast"] = "Bearish"

df.loc[
    df["Forecast Score"] >= 50,
    "Forecast",
] = "Neutral"

df.loc[
    df["Forecast Score"] >= 65,
    "Forecast",
] = "Bullish"

df.loc[
    df["Forecast Score"] >= 80,
    "Forecast",
] = "Very Bullish"

# ==========================================================
# Confidence
# ==========================================================

df["Confidence"] = df["Forecast Score"]

df["Risk"] = (

    100 - df["Confidence"]

).round(1)

# ==========================================================
# Output
# ==========================================================

output = df[
    [
        "Narrative",
        "Forecast",
        "Forecast Score",
        "Confidence",
        "Risk",
    ]
].sort_values(
    "Forecast Score",
    ascending=False,
)

output.to_csv(
    DATA / "narrative_forecast_v2.csv",
    index=False,
)

print("\n========================================")
print("FORECAST ENGINE")
print("========================================\n")

print(output)

print("\nSaved:")
print(DATA / "narrative_forecast_v2.csv")