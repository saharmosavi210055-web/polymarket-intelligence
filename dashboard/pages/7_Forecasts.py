import streamlit as st

from components.footer import footer

from utils.cache import get_intelligence

# =====================================================
# Load
# =====================================================

df = get_intelligence()

st.title("🔮 Forecast Engine")

st.caption("AI Forecast • Confidence • Risk")

st.divider()

if df.empty:

    st.warning("intelligence.csv not found.")

    st.stop()

# =====================================================
# KPI
# =====================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Forecasts",
    len(df)
)

c2.metric(
    "Avg Confidence",
    f"{df['Confidence'].mean():.1f}%"
)

high_risk = (df["Risk"] >= 70).sum()

c3.metric(
    "High Risk",
    int(high_risk)
)

bullish = df["Forecast"].astype(str).str.contains(
    "Bull",
    case=False,
).sum()

c4.metric(
    "Bullish",
    int(bullish)
)

st.divider()

# =====================================================
# Forecast Table
# =====================================================

st.subheader("Forecast Table")

st.dataframe(

    df[
        [
            "Narrative",
            "Forecast",
            "Forecast Score",
            "Confidence",
            "Risk",
            "Final Rating",
        ]
    ],

    hide_index=True,

    use_container_width=True,

)

# =====================================================
# Confidence
# =====================================================

st.divider()

st.subheader("Confidence Ranking")

confidence = df.sort_values(

    "Confidence",

    ascending=False,

)

st.bar_chart(

    confidence.set_index("Narrative")["Confidence"]

)

# =====================================================
# Forecast Score
# =====================================================

st.divider()

st.subheader("Forecast Score")

forecast = df.sort_values(

    "Forecast Score",

    ascending=False,

)

st.bar_chart(

    forecast.set_index("Narrative")["Forecast Score"]

)

# =====================================================
# High Confidence
# =====================================================

st.divider()

st.subheader("⭐ High Confidence")

high = df[df["Confidence"] >= 80]

st.dataframe(

    high[
        [
            "Narrative",
            "Forecast",
            "Confidence",
            "Forecast Score",
            "Final Rating",
        ]
    ],

    hide_index=True,

    use_container_width=True,

)

# =====================================================
# High Risk
# =====================================================

st.divider()

st.subheader("⚠️ High Risk")

risk = df[df["Risk"] >= 70]

st.dataframe(

    risk[
        [
            "Narrative",
            "Forecast",
            "Risk",
            "Forecast Score",
            "Final Rating",
        ]
    ],

    hide_index=True,

    use_container_width=True,

)

# =====================================================
# Best Opportunities
# =====================================================

st.divider()

st.subheader("🏆 Best Opportunities")

opportunity = df.copy()

opportunity["Opportunity Score"] = (
    opportunity["Confidence"]
    * opportunity["Forecast Score"]
    / 100
).round(2)

opportunity = opportunity.sort_values(
    "Opportunity Score",
    ascending=False,
)

st.dataframe(

    opportunity[
        [
            "Narrative",
            "Opportunity Score",
            "Forecast",
            "Confidence",
            "Forecast Score",
            "Final Rating",
        ]
    ],

    hide_index=True,

    use_container_width=True,

)
footer()