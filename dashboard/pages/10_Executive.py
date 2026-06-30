import streamlit as st

from components.footer import footer

from utils.cache import (
    get_intelligence,
    get_alerts,
)

# =====================================================
# Load
# =====================================================

intel = get_intelligence()
alerts = get_alerts()

st.title("📋 Executive Report")

st.caption("Daily Executive Intelligence Dashboard")

st.divider()

if intel.empty:

    st.warning("No intelligence data found.")

    st.stop()

# =====================================================
# KPI
# =====================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Narratives",
    len(intel)
)

c2.metric(
    "Top Score",
    f"{intel['Score'].max():.2f}"
)

c3.metric(
    "Average Score",
    f"{intel['Score'].mean():.2f}"
)

c4.metric(
    "Alerts",
    len(alerts)
)

st.divider()

# =====================================================
# Top Narratives
# =====================================================

st.subheader("🏆 Top Narratives")

st.dataframe(

    intel.sort_values(

        "Score",

        ascending=False

    ),

    hide_index=True,

    use_container_width=True

)

# =====================================================
# Forecast
# =====================================================

if "Forecast" in intel.columns:

    st.divider()

    st.subheader("🔮 Forecast")

    st.dataframe(

        intel[
            [
                "Narrative",
                "Forecast",
                "Forecast Score",
                "Confidence",
                "Risk",
            ]
        ],

        hide_index=True,

        use_container_width=True

    )

# =====================================================
# Signals
# =====================================================

if "Signal" in intel.columns:

    st.divider()

    st.subheader("📡 Trading Signals")

    st.dataframe(

        intel[
            [
                "Narrative",
                "Signal",
                "Trend",
                "Confidence",
            ]
        ],

        hide_index=True,

        use_container_width=True

    )

# =====================================================
# Capital Flow
# =====================================================

if "Capital Flow" in intel.columns:

    st.divider()

    st.subheader("💰 Capital Flow")

    st.dataframe(

        intel[
            [
                "Narrative",
                "Capital Flow",
                "Leadership",
                "Rotation Index",
            ]
        ],

        hide_index=True,

        use_container_width=True

    )

# =====================================================
# Alerts
# =====================================================

if not alerts.empty:

    st.divider()

    st.subheader("🚨 Active Alerts")

    st.dataframe(

        alerts,

        hide_index=True,

        use_container_width=True

    )

# =====================================================
# Executive Summary
# =====================================================

top = intel.sort_values(

    "Score",

    ascending=False

).iloc[0]

st.divider()

st.markdown(f"""
### Executive Summary

**Strongest Narrative:** **{top['Narrative']}**

**Score:** **{top['Score']:.2f}**

**Forecast:** **{top['Forecast']}**

**Confidence:** **{top['Confidence']:.1f}%**

**Final Rating:** **{top['Final Rating']}**

This report summarizes the outputs of the Intelligence Engine, Forecast Engine,
Signal Engine, Money Flow Engine and Alert Engine into a single executive view.
""")

st.success("✅ Executive Report Generated Successfully")
footer()