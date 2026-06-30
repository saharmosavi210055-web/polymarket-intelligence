import pandas as pd

from app.core.normalization import minmax
from app.core.velocity import calculate_velocity
from app.core.dominance import dominance_score


class NarrativeScorer:

    def __init__(self, df):

        self.df = df.copy()

    # ---------------------------------

    def normalize(self):

        self.df["Momentum Score"] = minmax(
            self.df["Momentum (%)"]
        )

        self.df["Acceleration Score"] = minmax(
            self.df["Acceleration"]
        )

        self.df["Volume Score"] = minmax(
            self.df["Volume"]
        )

        self.df["Market Score"] = minmax(
            self.df["Markets"]
        )

        self.df["Velocity"] = self.df.apply(
            calculate_velocity,
            axis=1
        )

        self.df["Velocity Score"] = minmax(
            self.df["Velocity"]
        )

        self.df["Dominance"] = self.df.apply(
            dominance_score,
            axis=1
        )

        return self.df

    # ---------------------------------

    def score(self):

        self.normalize()

        self.df["Score"] = (

            self.df["Momentum Score"] * 0.30 +

            self.df["Acceleration Score"] * 0.20 +

            self.df["Velocity Score"] * 0.20 +

            self.df["Dominance"] * 0.20 +

            self.df["Market Score"] * 0.10

        ) * 100

        self.df["Score"] = self.df["Score"].round(2)

        return self.df

    # ---------------------------------

    def rank(self):

        self.score()

        self.df = self.df.sort_values(
            "Score",
            ascending=False
        )

        self.df["Rank"] = range(
            1,
            len(self.df) + 1
        )

        return self.df.reset_index(drop=True)