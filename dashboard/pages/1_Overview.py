import streamlit as st

from components.footer import footer

from utils.cache import (
    get_intelligence,
)

from utils.loader import (
    regime,
)

from components.charts import (
    bar,
    scatter,
)

# ==========================================================
# LOAD
# ==========================================================

df = get_intelligence()

market = regime()

# ==========================================================
# HEADER
# ==========================================================

st.title("📊 Polymarket Intelligence Dashboard")

st.caption("Complete Narrative Intelligence System")

st.divider()

# ==========================================================
# MARKET REGIME
# ==========================================================

if not market.empty:

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Market Regime",
        market.iloc[0]["Regime"]
    )

    c2.metric(
        "Confidence",
        f'{market.iloc[0]["Confidence"]:.1f}%'
    )

    c3.metric(
        "Breadth",
        f'{market.iloc[0]["Breadth"]:.1f}%'
    )

    c4.metric(
        "Average Score",
        f'{market.iloc[0]["Average Score"]:.2f}'
    )

st.divider()

# ==========================================================
# TOP NARRATIVES
# ==========================================================

st.subheader("🏆 Top Narratives")

cols = [
    "Rank",
    "Narrative",
    "Score",
    "Forecast",
    "Master Score",
    "Final Rating",
]

cols = [c for c in cols if c in df.columns]

st.dataframe(
    df[cols],
    hide_index=True,
    use_container_width=True,
)

# ==========================================================
# SCORE
# ==========================================================

st.divider()

st.subheader("Narrative Score")

fig = bar(
    df.sort_values(
        "Score",
        ascending=False
    ).head(10),
    "Narrative",
    "Score",
    "Top Narrative Score"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# MASTER SCORE
# ==========================================================

if "Master Score" in df.columns:

    st.divider()

    st.subheader("Master Score")

    fig = bar(
        df.sort_values(
            "Master Score",
            ascending=False
        ),
        "Narrative",
        "Master Score",
        "Master Ranking"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# OPPORTUNITY MAP
# ==========================================================

if (
    "Momentum (%)" in df.columns
    and
    "Acceleration" in df.columns
):

    st.divider()

    st.subheader("Opportunity Map")

    color = (
        "Master Score"
        if "Master Score" in df.columns
        else "Score"
    )

    fig = scatter(
        df,
        x="Momentum (%)",
        y="Acceleration",
        size="Score",
        color=color,
        title="Momentum vs Acceleration"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# MASTER TABLE
# ==========================================================

st.divider()

st.subheader("Complete Intelligence")

st.dataframe(
    df,
    hide_index=True,
    use_container_width=True
)
footer()