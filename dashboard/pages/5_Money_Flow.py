import streamlit as st

from components.footer import footer

from utils.cache import get_intelligence

# =====================================================
# Load
# =====================================================

df = get_intelligence()

st.title("💰 Money Flow")
st.caption("Capital Rotation Across Narratives")

st.divider()

if df.empty:

    st.warning("intelligence.csv not found.")
    st.stop()

# =====================================================
# KPI
# =====================================================

c1, c2, c3 = st.columns(3)

c1.metric(
    "Narratives",
    len(df)
)

c2.metric(
    "Average Rotation",
    f"{df['Rotation Index'].mean():.1f}"
)

inflow = (df["Capital Flow"] == "Strong Inflow").sum() + (
    df["Capital Flow"] == "Inflow"
).sum()

c3.metric(
    "Capital Inflow",
    int(inflow)
)

st.divider()

# =====================================================
# Money Flow Table
# =====================================================

st.subheader("Capital Flow")

show = df[
    [
        "Narrative",
        "Capital Flow",
        "Rotation Index",
        "Leadership",
        "Confidence",
        "Score",
        "Final Rating",
    ]
]

st.dataframe(
    show,
    hide_index=True,
    use_container_width=True,
)

# =====================================================
# Rotation Chart
# =====================================================

st.divider()

st.subheader("Rotation Index")

chart = df.sort_values(
    "Rotation Index",
    ascending=False,
)

st.bar_chart(
    chart.set_index("Narrative")["Rotation Index"]
)

# =====================================================
# Inflow
# =====================================================

st.divider()

st.subheader("🟢 Capital Inflow")

inflow_df = df[
    df["Capital Flow"].isin(
        [
            "Strong Inflow",
            "Inflow",
        ]
    )
]

st.dataframe(
    inflow_df,
    hide_index=True,
    use_container_width=True,
)

# =====================================================
# Outflow
# =====================================================

st.divider()

st.subheader("🔴 Capital Outflow")

outflow_df = df[
    df["Capital Flow"].isin(
        [
            "Outflow",
            "Strong Outflow",
        ]
    )
]

st.dataframe(
    outflow_df,
    hide_index=True,
    use_container_width=True,
)

# =====================================================
# Strongest Rotation
# =====================================================

st.divider()

st.subheader("🏆 Strongest Capital Rotation")

leaders = df.sort_values(
    "Rotation Index",
    ascending=False,
)

st.dataframe(
    leaders[
        [
            "Narrative",
            "Rotation Index",
            "Capital Flow",
            "Leadership",
            "Score",
            "Final Rating",
        ]
    ],
    hide_index=True,
    use_container_width=True,
)
footer()