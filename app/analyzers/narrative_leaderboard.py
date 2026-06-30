import pandas as pd

# =====================================================
# LOAD
# =====================================================

ranking = pd.read_csv("data/narrative_ranking.csv")

intel = pd.read_csv("data/narrative_intelligence.csv")

rotation = pd.read_csv("data/capital_rotation.csv")

early = pd.read_csv("data/early_trends.csv")

# =====================================================
# MERGE
# =====================================================

df = ranking.merge(

    intel[
        [
            "Narrative",
            "Confidence",
            "Trend"
        ]
    ],

    on="Narrative"

)

df = df.merge(

    rotation[
        [
            "Narrative",
            "Rotation Index",
            "Capital Flow"
        ]
    ],

    on="Narrative"

)

df = df.merge(

    early[
        [
            "Narrative",
            "Early Trend Score",
            "Stage",
            "Signal"
        ]
    ],

    on="Narrative"

)

# =====================================================
# FINAL SCORE
# =====================================================

df["Final Score"] = (

    df["Score"] * 0.40 +

    df["Confidence"] * 0.25 +

    df["Rotation Index"] * 0.20 +

    df["Early Trend Score"] * 0.15

)

# =====================================================
# RATING
# =====================================================

def rating(score):

    if score >= 85:
        return "AAA"

    if score >= 70:
        return "AA"

    if score >= 55:
        return "A"

    if score >= 40:
        return "BBB"

    if score >= 25:
        return "BB"

    return "B"

df["Rating"] = df["Final Score"].apply(rating)

# =====================================================
# SORT
# =====================================================

df = df.sort_values(

    "Final Score",

    ascending=False

).reset_index(drop=True)

df["Leaderboard Rank"] = range(

    1,

    len(df)+1

)

# =====================================================
# PRINT
# =====================================================

print()

print("="*110)

print("NARRATIVE LEADERBOARD")

print("="*110)

for _, row in df.iterrows():

    print()

    print("="*70)

    print(f"#{row['Leaderboard Rank']}  {row['Narrative']}")

    print("="*70)

    print(f"Rating          : {row['Rating']}")

    print(f"Final Score     : {row['Final Score']:.2f}")

    print(f"Narrative Score : {row['Score']:.2f}")

    print(f"Confidence      : {row['Confidence']:.1f}")

    print(f"Rotation Index  : {row['Rotation Index']:.2f}")

    print(f"Early Trend     : {row['Early Trend Score']:.2f}")

    print(f"Trend           : {row['Trend']}")

    print(f"Stage           : {row['Stage']}")

    print(f"Capital Flow    : {row['Capital Flow']}")

    print(f"Signal          : {row['Signal']}")

# =====================================================
# SAVE
# =====================================================

df.to_csv(

    "data/narrative_leaderboard.csv",

    index=False

)

print()

print("Saved: data/narrative_leaderboard.csv")