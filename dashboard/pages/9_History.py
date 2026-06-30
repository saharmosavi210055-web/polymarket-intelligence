import streamlit as st
import pandas as pd

from components.footer import footer

from utils.cache import get_history

# =====================================================
# Load
# =====================================================

history = get_history()

st.title("📜 History")

st.caption("Historical Ranking Comparison")

st.divider()

if history.empty:

    st.warning("No history available.")

    st.stop()

# =====================================================
# KPIs
# =====================================================

improved = 0
declined = 0
unchanged = 0

if "Rank Change" in history.columns:

    improved = len(
        history[
            history["Rank Change"] > 0
        ]
    )

    declined = len(
        history[
            history["Rank Change"] < 0
        ]
    )

    unchanged = len(
        history[
            history["Rank Change"] == 0
        ]
    )

c1, c2, c3, c4 = st.columns(4)

c1.metric("Narratives", len(history))
c2.metric("Improved", improved)
c3.metric("Declined", declined)
c4.metric("Unchanged", unchanged)

st.divider()

# =====================================================
# History Table
# =====================================================

st.subheader("Ranking History")

st.dataframe(

    history,

    use_container_width=True,

    hide_index=True

)

# =====================================================
# Biggest Winners
# =====================================================

if "Rank Change" in history.columns:

    st.divider()

    st.subheader("🏆 Biggest Improvements")

    winners = history.sort_values(

        "Rank Change",

        ascending=False

    ).head(10)

    st.dataframe(

        winners,

        use_container_width=True,

        hide_index=True

    )

# =====================================================
# Biggest Losers
# =====================================================

if "Rank Change" in history.columns:

    st.divider()

    st.subheader("📉 Biggest Declines")

    losers = history.sort_values(

        "Rank Change"

    ).head(10)

    st.dataframe(

        losers,

        use_container_width=True,

        hide_index=True

    )

# =====================================================
# Score Change
# =====================================================

if "Score Change" in history.columns:

    st.divider()

    st.subheader("Score Change")

    chart = history.sort_values(

        "Score Change",

        ascending=False

    )

    st.bar_chart(

        chart.set_index(

            "Narrative"

        )["Score Change"]

    )

# =====================================================
# Rank Change
# =====================================================

if "Rank Change" in history.columns:

    st.divider()

    st.subheader("Rank Change")

    chart = history.sort_values(

        "Rank Change",

        ascending=False

    )

    st.bar_chart(

        chart.set_index(

            "Narrative"

        )["Rank Change"]

    )
footer()