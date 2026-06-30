import streamlit as st

from components.footer import footer

from utils.cache import get_intelligence

from components.charts import (
    scatter,
    treemap,
    bar,
    gauge,
)

# =====================================================
# Load
# =====================================================

df = get_intelligence()

if df.empty:
    st.error("intelligence.csv not found")
    st.stop()

# =====================================================
# Header
# =====================================================

st.title("🧠 Narrative Intelligence")

st.caption("Complete Narrative Analytics Engine")

st.divider()

# =====================================================
# Selector
# =====================================================

selected = st.selectbox(

    "Narrative",

    df["Narrative"].tolist()

)

row = df[df["Narrative"] == selected].iloc[0]

# =====================================================
# KPI
# =====================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Score",
    f"{row['Score']:.2f}"
)

c2.metric(
    "Forecast",
    row["Forecast"]
)

c3.metric(
    "Rating",
    row["Final Rating"]
)

c4.metric(
    "Confidence",
    f"{row['Confidence']:.1f}%"
)

# =====================================================
# Gauge
# =====================================================

st.plotly_chart(

    gauge(

        row["Score"],

        "Narrative Score"

    ),

    use_container_width=True,

)

# =====================================================
# Intelligence Metrics
# =====================================================

st.divider()

a, b, c, d = st.columns(4)

a.metric(
    "Alpha",
    row["Alpha"]
)

b.metric(
    "Capital Flow",
    row["Capital Flow"]
)

c.metric(
    "Leadership",
    row["Leadership"]
)

d.metric(
    "Risk",
    f"{row['Risk']:.1f}"
)

# =====================================================
# Bubble
# =====================================================

st.divider()

st.subheader("🫧 Opportunity Map")

fig = scatter(

    df,

    x="Momentum (%)",

    y="Acceleration",

    size="Score",

    color="Master Score",

    title="Momentum vs Acceleration",

)

st.plotly_chart(

    fig,

    use_container_width=True,

)

# =====================================================
# Treemap
# =====================================================

st.divider()

st.subheader("🌳 Narrative Strength")

fig = treemap(

    df,

    value="Score",

    color="Master Score",

    title="Narrative Strength",

)

st.plotly_chart(

    fig,

    use_container_width=True,

)

# =====================================================
# Top Narratives
# =====================================================

st.divider()

st.subheader("🏆 Top Narratives")

fig = bar(

    df.sort_values(

        "Score",

        ascending=False,

    ).head(15),

    "Narrative",

    "Score",

    "Top Narrative Scores",

)

st.plotly_chart(

    fig,

    use_container_width=True,

)

# =====================================================
# Intelligence Table
# =====================================================

st.divider()

st.subheader("📋 Narrative Intelligence")

cols = [

    "Rank",

    "Narrative",

    "Score",

    "Forecast",

    "Confidence",

    "Alpha",

    "Master Score",

    "Final Rating",

]

cols = [c for c in cols if c in df.columns]

st.dataframe(

    df[cols].sort_values(

        "Score",

        ascending=False,

    ),

    use_container_width=True,

    hide_index=True,

)
footer()