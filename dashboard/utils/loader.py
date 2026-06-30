from pathlib import Path
import pandas as pd

DATA = Path("data")


def load_csv(name: str):

    file = DATA / name

    if not file.exists():
        return pd.DataFrame()

    return pd.read_csv(file)


# =====================================================
# Core
# =====================================================

def rankings():
    return load_csv("narrative_ranking.csv")


def momentum():
    return load_csv("narrative_momentum.csv")


def acceleration():
    return load_csv("narrative_acceleration.csv")


def intelligence():
    return load_csv("intelligence.csv")


# =====================================================
# Capital
# =====================================================

def money_flow():
    return load_csv("capital_rotation.csv")


def rotation():
    return load_csv("capital_rotation.csv")


def rotation_events():
    return load_csv("capital_rotation_events.csv")


# =====================================================
# Trend
# =====================================================

def signals():
    return load_csv("early_trends.csv")


def early_trends():
    return load_csv("early_trends.csv")


# =====================================================
# Alpha
# =====================================================

def alpha():
    return load_csv("alpha_scanner.csv")


# =====================================================
# Opportunity
# =====================================================

def opportunity():
    return load_csv("opportunity_engine.csv")


# =====================================================
# Leaderboard
# =====================================================

def leaderboard():
    return load_csv("narrative_leaderboard.csv")


# =====================================================
# Master Dashboard
# =====================================================

def master():
    return load_csv("master_dashboard.csv")


# =====================================================
# Market Regime
# =====================================================

def regime():
    return load_csv("market_regime.csv")


# =====================================================
# Forecast
# =====================================================

def forecast():

    if (DATA / "narrative_forecast_v2.csv").exists():
        return load_csv("narrative_forecast_v2.csv")

    if (DATA / "narrative_forecast.csv").exists():
        return load_csv("narrative_forecast.csv")

    return pd.DataFrame()


# =====================================================
# Alerts
# =====================================================

def alerts():

    if (DATA / "alerts.csv").exists():
        return load_csv("alerts.csv")

    return pd.DataFrame()


# =====================================================
# History
# =====================================================

def history():

    if (DATA / "history_summary.csv").exists():
        return load_csv("history_summary.csv")

    return pd.DataFrame()


# =====================================================
# Dashboard Extras
# =====================================================

def topic_distribution():
    return load_csv("topic_distribution.csv")


def narrative_heatmap():
    return load_csv("narrative_heatmap.csv")


def top_drivers():
    return load_csv("top_market_drivers.csv")

def markets():

    file = DATA / "markets_clean.json"

    if file.exists():

        return pd.read_json(file)

    file = DATA / "markets.json"

    if file.exists():

        return pd.read_json(file)

    return pd.DataFrame()

def correlation():

    return load_csv("correlation_matrix.csv")

