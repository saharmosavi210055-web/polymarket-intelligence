import pandas as pd


def build_correlation(df):

    numeric = df.select_dtypes(include="number")

    corr = numeric.corr().round(3)

    return corr