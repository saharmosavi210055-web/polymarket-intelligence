import pandas as pd


def build_opportunity_matrix(df):

    df = df.copy()

    df["Opportunity Score"] = (

        df["Score"] * 0.50 +

        df["Momentum (%)"] * 20 * 0.30 +

        df["Acceleration"] * 20 * 0.20

    ).round(2)

    conditions = [

        (df["Opportunity Score"] >= 80),

        (df["Opportunity Score"] >= 60),

        (df["Opportunity Score"] >= 40),

    ]

    labels = [

        "🔥 Strong Buy",

        "🟢 Buy",

        "🟡 Watch"

    ]

    df["Opportunity"] = "🔴 Avoid"

    for cond, label in zip(conditions, labels):

        df.loc[cond, "Opportunity"] = label

    return df.sort_values(

        "Opportunity Score",

        ascending=False

    )