from pathlib import Path
import pandas as pd

DATA = Path("data")


def load(name):
    file = DATA / name
    if file.exists():
        return pd.read_csv(file)
    return pd.DataFrame()


ranking = load("narrative_ranking.csv")
leaderboard = load("narrative_leaderboard.csv")
rotation = load("capital_rotation.csv")
alpha = load("alpha_scanner.csv")
forecast = load("narrative_forecast_v2.csv")
master = load("master_dashboard.csv")

df = ranking.copy()

# -----------------------------
# Merge Leaderboard
# -----------------------------

if not leaderboard.empty:

    cols = [
        c
        for c in [
            "Narrative",
            "Trend",
            "Stage",
            "Signal",
            "Rating",
        ]
        if c in leaderboard.columns
    ]

    df = df.merge(
        leaderboard[cols],
        on="Narrative",
        how="left",
    )

# -----------------------------
# Merge Rotation
# -----------------------------

if not rotation.empty:

    cols = [
        c
        for c in [
            "Narrative",
            "Capital Flow",
            "Leadership",
            "Rotation Index",
        ]
        if c in rotation.columns
    ]

    df = df.merge(
        rotation[cols],
        on="Narrative",
        how="left",
    )

# -----------------------------
# Merge Alpha
# -----------------------------

if not alpha.empty:

    cols = [
        c
        for c in [
            "Narrative",
            "Alpha",
            "Alpha Score",
            "Opportunity",
            "Conviction",
        ]
        if c in alpha.columns
    ]

    df = df.merge(
        alpha[cols],
        on="Narrative",
        how="left",
    )

# -----------------------------
# Merge Forecast
# -----------------------------

if not forecast.empty:

    df = df.merge(
        forecast,
        on="Narrative",
        how="left",
    )

# -----------------------------
# Merge Master
# -----------------------------

if not master.empty:

    cols = [
        c
        for c in [
            "Narrative",
            "Master Score",
        ]
        if c in master.columns
    ]

    df = df.merge(
        master[cols],
        on="Narrative",
        how="left",
    )

# -----------------------------
# Final Rating
# -----------------------------

df["Final Rating"] = "C"

df.loc[df["Master Score"] >= 2, "Final Rating"] = "B"
df.loc[df["Master Score"] >= 4, "Final Rating"] = "BB"
df.loc[df["Master Score"] >= 6, "Final Rating"] = "BBB"
df.loc[df["Master Score"] >= 8, "Final Rating"] = "A"
df.loc[df["Master Score"] >= 10, "Final Rating"] = "AA"
df.loc[df["Master Score"] >= 12, "Final Rating"] = "AAA"

df = df.sort_values(
    "Master Score",
    ascending=False,
)

df.to_csv(
    DATA / "intelligence.csv",
    index=False,
)

print("\nSaved:")
print(DATA / "intelligence.csv")

print(df.head())