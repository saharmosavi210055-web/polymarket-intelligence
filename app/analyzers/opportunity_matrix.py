import pandas as pd

from app.analytics.opportunity_matrix import build_opportunity_matrix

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

result = build_opportunity_matrix(df)

result.to_csv(

    "data/opportunity_matrix.csv",

    index=False

)

print(result.head())