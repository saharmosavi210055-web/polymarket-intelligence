import pandas as pd


def load_topic_distribution():
    return pd.read_csv("data/topic_distribution.csv")


def load_narrative_heatmap():
    return pd.read_csv("data/narrative_heatmap.csv")


def load_narrative_momentum():
    return pd.read_csv("data/narrative_momentum.csv")


def load_top_drivers():
    return pd.read_csv("data/top_market_drivers.csv")


# =====================================================
# NEW ANALYTICS
# =====================================================

def load_narrative_intelligence():
    return pd.read_csv("data/narrative_intelligence.csv")


def load_capital_rotation():
    return pd.read_csv("data/capital_rotation.csv")


def load_rotation_events():
    return pd.read_csv("data/capital_rotation_events.csv")


def load_market_regime():
    return pd.read_csv("data/market_regime.csv")


def load_early_trends():
    return pd.read_csv("data/early_trends.csv")


def load_leaderboard():
    return pd.read_csv("data/narrative_leaderboard.csv")


def load_opportunity_engine():
    return pd.read_csv("data/opportunity_engine.csv")


def load_alpha_scanner():
    return pd.read_csv("data/alpha_scanner.csv")


def load_master_dashboard():
    return pd.read_csv("data/master_dashboard.csv")