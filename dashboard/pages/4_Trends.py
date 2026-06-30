import streamlit as st

from components.footer import footer

from utils.cache import (
    get_rankings,
    get_momentum,
    get_acceleration,
)

st.title("📈 Trend Engine")
st.caption("Momentum • Acceleration • Trend Rotation")

# ======================================================
# LOAD
# ======================================================

ranking = get_rankings()
momentum = get_momentum()
acceleration = get_acceleration()

df = ranking.copy()

# ---------------- Momentum ----------------

if not momentum.empty:

    cols = ["Narrative"]

    if "Momentum (%)" in momentum.columns:
        cols.append("Momentum (%)")

    df = df.merge(
        momentum[cols],
        on="Narrative",
        how="left",
        suffixes=("", "_m"),
    )

# ---------------- Acceleration ----------------

if not acceleration.empty:

    cols = ["Narrative"]

    if "Acceleration" in acceleration.columns:
        cols.append("Acceleration")

    df = df.merge(
        acceleration[cols],
        on="Narrative",
        how="left",
        suffixes=("", "_a"),
    )

# ======================================================
# FIX DUPLICATE COLUMNS
# ======================================================

for c in df.columns:

    if c.startswith("Momentum") and c != "Momentum (%)":
        df["Momentum (%)"] = df[c]

for c in df.columns:

    if c.startswith("Acceleration") and c != "Acceleration":
        df["Acceleration"] = df[c]

if "Momentum (%)" not in df.columns:
    df["Momentum (%)"] = 0

if "Acceleration" not in df.columns:
    df["Acceleration"] = 0

df["Momentum (%)"] = df["Momentum (%)"].fillna(0)
df["Acceleration"] = df["Acceleration"].fillna(0)

# ======================================================
# KPI
# ======================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric("Narratives", len(df))
c2.metric("Avg Score", f"{df['Score'].mean():.2f}")
c3.metric("Avg Momentum", f"{df['Momentum (%)'].mean():.2f}%")
c4.metric("Avg Acceleration", f"{df['Acceleration'].mean():.2f}x")

st.divider()

# ======================================================
# CHARTS
# ======================================================

left, right = st.columns(2)

with left:

    st.subheader("🚀 Highest Momentum")

    top = df.sort_values(
        "Momentum (%)",
        ascending=False,
    ).head(10)

    st.bar_chart(
        top.set_index("Narrative")["Momentum (%)"]
    )

with right:

    st.subheader("⚡ Highest Acceleration")

    top = df.sort_values(
        "Acceleration",
        ascending=False,
    ).head(10)

    st.bar_chart(
        top.set_index("Narrative")["Acceleration"]
    )

st.divider()

# ======================================================
# Rotation
# ======================================================

df["Rotation"] = (
    df["Momentum (%)"]
    * df["Acceleration"]
)

st.subheader("🔄 Capital Rotation")

st.bar_chart(
    df.sort_values(
        "Rotation",
        ascending=False,
    ).set_index("Narrative")["Rotation"]
)

st.divider()

# ======================================================
# Ranking
# ======================================================

st.subheader("🏆 Strongest Narratives")

st.dataframe(
    df.sort_values(
        "Score",
        ascending=False,
    ),
    use_container_width=True,
    hide_index=True,
)

st.divider()

# ======================================================
# Opportunity
# ======================================================

st.subheader("🎯 Opportunity Scanner")

opp = df[
    (df["Momentum (%)"] > 1)
    &
    (df["Acceleration"] > 1)
]

st.dataframe(
    opp,
    use_container_width=True,
    hide_index=True,
)

st.divider()

# ======================================================
# Weak
# ======================================================

st.subheader("📉 Weak Narratives")

weak = df.sort_values(
    "Rotation"
).head(10)

st.dataframe(
    weak,
    use_container_width=True,
    hide_index=True,
)
footer()