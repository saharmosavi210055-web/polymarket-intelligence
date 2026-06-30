import pandas as pd


class RotationEngine:

    def __init__(self, df: pd.DataFrame):

        self.df = df.copy()

    # =====================================================
    # Rotation Index
    # =====================================================

    def calculate(self):

        self.df["Rotation Index"] = (

            self.df["Momentum (%)"] *
            self.df["Acceleration"] *
            self.df["Score"]

        ).round(2)

        # ------------------------

        def state(x):

            if x >= 300:
                return "Leading"

            if x >= 120:
                return "Rising"

            if x >= 40:
                return "Stable"

            return "Weak"

        self.df["Rotation State"] = self.df[
            "Rotation Index"
        ].apply(state)

        # ------------------------

        def capital(x):

            if x >= 300:
                return "Strong Inflow"

            if x >= 120:
                return "Inflow"

            if x >= 40:
                return "Neutral"

            return "Outflow"

        self.df["Capital Flow"] = self.df[
            "Rotation Index"
        ].apply(capital)

        # ------------------------

        def leadership(score):

            if score >= 60:
                return "Leader"

            if score >= 40:
                return "Challenger"

            if score >= 20:
                return "Follower"

            return "Lagging"

        self.df["Leadership"] = self.df[
            "Score"
        ].apply(leadership)

        # ------------------------

        self.df["Confidence"] = (

            self.df["Score"] * 0.6 +

            self.df["Momentum (%)"] * 10 * 0.2 +

            self.df["Acceleration"] * 20 * 0.2

        ).round(1)

        return self.df.sort_values(
            "Rotation Index",
            ascending=False
        ).reset_index(drop=True)

    # =====================================================
    # Rotation Events
    # =====================================================

    def rotation_events(self):

        if "Rotation Index" not in self.df.columns:
            self.calculate()

        events = self.df[[
            "Narrative",
            "Rotation Index",
            "Rotation State",
            "Capital Flow"
        ]].copy()

        def event(row):

            if row["Rotation State"] == "Leading":
                return "Leadership Rotation"

            if row["Rotation State"] == "Rising":
                return "Emerging Narrative"

            if row["Rotation State"] == "Stable":
                return "Holding Trend"

            return "Capital Exit"

        events["Event"] = events.apply(
            event,
            axis=1
        )

        return events