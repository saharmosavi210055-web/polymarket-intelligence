import streamlit as st

from components.footer import footer

from utils.cache import get_intelligence

# =====================================================
# Load
# =====================================================

df = get_intelligence()

st.title("🚨 Alert Center")

st.caption("Real-Time Narrative Alerts")

st.divider()

if df.empty:

    st.warning("intelligence.csv not found.")

    st.stop()

# =====================================================
# Build Alerts
# =====================================================

alerts = df.copy()

alerts["Alert"] = "Normal"

alerts.loc[
    alerts["Forecast"] == "Very Bullish",
    "Alert",
] = "Bullish Opportunity"

alerts.loc[
    alerts["Confidence"] >= 90,
    "Alert",
] = "Critical Opportunity"

alerts.loc[
    alerts["Risk"] >= 80,
    "Alert",
] = "High Risk"

alerts.loc[
    alerts["Rotation Index"] >= alerts["Rotation Index"].quantile(0.9),
    "Alert",
] = "Capital Explosion"

alerts["Priority"] = (
    alerts["Forecast Score"]
    + alerts["Confidence"]
    - alerts["Risk"]
).round(1)

# =====================================================
# KPI
# =====================================================

critical = alerts["Alert"].isin(
    [
        "Critical Opportunity",
        "Capital Explosion",
    ]
).sum()

watch = alerts["Alert"].isin(
    [
        "Bullish Opportunity",
        "High Risk",
    ]
).sum()

normal = len(alerts) - critical - watch

c1, c2, c3, c4 = st.columns(4)

c1.metric("Alerts", len(alerts))
c2.metric("Critical", int(critical))
c3.metric("Watch", int(watch))
c4.metric("Normal", int(normal))

st.divider()

# =====================================================
# Alert Table
# =====================================================

st.subheader("All Alerts")

st.dataframe(

    alerts[
        [
            "Narrative",
            "Alert",
            "Priority",
            "Forecast",
            "Confidence",
            "Risk",
            "Final Rating",
        ]
    ],

    hide_index=True,

    use_container_width=True,

)

# =====================================================
# Critical
# =====================================================

st.divider()

st.subheader("🔥 Critical Alerts")

critical_df = alerts[
    alerts["Alert"].isin(
        [
            "Critical Opportunity",
            "Capital Explosion",
        ]
    )
]

st.dataframe(

    critical_df,

    hide_index=True,

    use_container_width=True,

)

# =====================================================
# Opportunity
# =====================================================

st.divider()

st.subheader("🚀 Opportunity Alerts")

buy_df = alerts[
    alerts["Forecast"].str.contains(
        "Bull",
        case=False,
        na=False,
    )
]

st.dataframe(

    buy_df,

    hide_index=True,

    use_container_width=True,

)

# =====================================================
# Risk
# =====================================================

st.divider()

st.subheader("⚠️ Risk Alerts")

risk_df = alerts[
    alerts["Risk"] >= 70
]

st.dataframe(

    risk_df,

    hide_index=True,

    use_container_width=True,

)

# =====================================================
# Distribution
# =====================================================

st.divider()

st.subheader("Alert Distribution")

st.bar_chart(
    alerts["Alert"].value_counts()
)

# =====================================================
# Highest Priority
# =====================================================

st.divider()

st.subheader("🏆 Highest Priority")

top = alerts.sort_values(
    "Priority",
    ascending=False,
)

st.dataframe(

    top[
        [
            "Narrative",
            "Alert",
            "Priority",
            "Forecast",
            "Confidence",
            "Risk",
            "Final Rating",
        ]
    ],

    hide_index=True,

    use_container_width=True,

)
footer()