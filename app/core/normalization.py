import pandas as pd


def minmax(series: pd.Series) -> pd.Series:
    """
    Normalize values between 0 and 1.
    """

    series = series.fillna(0)

    if series.max() == series.min():
        return pd.Series(1.0, index=series.index)

    return (series - series.min()) / (series.max() - series.min())


def inverse(series: pd.Series) -> pd.Series:
    """
    Inverse normalization.
    Smaller values become larger scores.
    """

    return 1 - minmax(series)


def percentage(series: pd.Series) -> pd.Series:
    """
    Convert to percentage of max.
    """

    series = series.fillna(0)

    if series.max() == 0:
        return series

    return series / series.max()


def zscore(series: pd.Series) -> pd.Series:
    """
    Standard score.
    """

    std = series.std()

    if std == 0:
        return pd.Series(0, index=series.index)

    return (series - series.mean()) / std