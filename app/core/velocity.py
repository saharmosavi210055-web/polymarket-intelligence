import pandas as pd


def velocity(momentum, acceleration):
    """
    Narrative velocity.
    """

    return momentum * acceleration


def growth_rate(current, previous):

    if previous == 0:
        return 0

    return (current - previous) / previous


def velocity_score(df):

    return df["Momentum (%)"] * df["Acceleration"]