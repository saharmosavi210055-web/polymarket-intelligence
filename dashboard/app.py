import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Polymarket Intelligence",
    page_icon="📊",
    layout="wide"
)

# ============================================
# Sidebar
# ============================================

st.sidebar.title("🧠 Polymarket Intelligence")

st.sidebar.success("System Status: Online")

st.sidebar.markdown("---")

st.sidebar.info("""
Modules

• Intelligence
• Trend Engine
• Money Flow
• Forecast
• Alerts
• History
• Correlation
• Graph
• Markets
""")

st.sidebar.markdown("---")

st.sidebar.caption("Version 2.0")

# ============================================
# Load
# ============================================

intel = pd.read_csv("data/intelligence.csv")
regime = pd.read_csv("data/market_regime.csv")

# ============================================
# Header
# ============================================

st.title("🧠 Polymarket Intelligence Dashboard")

# ============================================
# KPIs
# ============================================

c1, c2, c3 = st.columns(3)

c1.metric(
    "Market Regime",
    regime.iloc[0]["Regime"]
)

c2.metric(
    "Confidence",
    f"{regime.iloc[0]['Confidence']:.1f}%"
)

c3.metric(
    "Breadth",
    f"{regime.iloc[0]['Breadth']:.1f}%"
)

st.divider()

# ============================================
# Master Ranking
# ============================================

st.subheader("Master Intelligence Ranking")

cols = [
    "Rank",
    "Narrative",
    "Score",
    "Forecast",
    "Signal",
    "Capital Flow",
    "Master Score",
    "Final Rating",
]

cols = [c for c in cols if c in intel.columns]

st.dataframe(
    intel[cols],
    use_container_width=True,
    hide_index=True
)

st.divider()

# ============================================
# Leaderboard
# ============================================

st.subheader("Narrative Leaderboard")

leader_cols = [
    "Rank",
    "Narrative",
    "Score",
    "Trend",
    "Forecast",
    "Signal",
    "Final Rating",
]

leader_cols = [c for c in leader_cols if c in intel.columns]

st.dataframe(
    intel.sort_values(
        "Score",
        ascending=False
    )[leader_cols],
    use_container_width=True,
    hide_index=True
)

st.divider()

# ============================================
# Top Opportunities
# ============================================

st.subheader("Top Opportunities")

top = intel.sort_values(
    "Master Score",
    ascending=False
).head(5)

for _, row in top.iterrows():

    st.markdown(f"""
### {row['Narrative']}

- ⭐ Rating : **{row['Final Rating']}**
- 📊 Score : **{row['Score']:.2f}**
- 🔮 Forecast : **{row['Forecast']}**
- 📡 Signal : **{row['Signal']}**
- 💰 Capital Flow : **{row['Capital Flow']}**
- 🎯 Confidence : **{row['Confidence']:.1f}%**
""")

    st.divider()