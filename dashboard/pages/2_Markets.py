import streamlit as st
import pandas as pd

from components.footer import footer

from utils.loader import markets

# ==========================================================
# LOAD
# ==========================================================

df = markets()

if df.empty:
    st.error("markets_clean.json not found")
    st.stop()

# ==========================================================
# Safe Columns
# ==========================================================

for col in [
    "volumeNum",
    "volume24hr",
    "liquidityNum",
]:
    if col not in df.columns:
        df[col] = 0

if "active" not in df.columns:
    df["active"] = False

if "question" not in df.columns:
    df["question"] = "Unknown"

# ==========================================================
# HEADER
# ==========================================================

st.title("🌍 Markets")

st.caption("Browse all Polymarket Markets")

st.divider()

# ==========================================================
# KPIs
# ==========================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Markets",
    len(df)
)

c2.metric(
    "Total Volume",
    f"${df['volumeNum'].fillna(0).sum():,.0f}"
)

c3.metric(
    "24H Volume",
    f"${df['volume24hr'].fillna(0).sum():,.0f}"
)

c4.metric(
    "Active",
    int(df["active"].fillna(False).sum())
)

st.divider()

# ==========================================================
# Search
# ==========================================================

query = st.text_input("🔍 Search Market")

if query:

    df = df[
        df["question"].astype(str).str.contains(
            query,
            case=False,
            na=False,
        )
    ]

# ==========================================================
# Sort
# ==========================================================

sort = st.selectbox(
    "Sort By",
    [
        "24H Volume",
        "Total Volume",
        "Liquidity",
    ],
)

if sort == "24H Volume":

    df = df.sort_values(
        "volume24hr",
        ascending=False,
    )

elif sort == "Liquidity":

    df = df.sort_values(
        "liquidityNum",
        ascending=False,
    )

else:

    df = df.sort_values(
        "volumeNum",
        ascending=False,
    )

# ==========================================================
# Table
# ==========================================================

table = df[
    [
        "question",
        "volume24hr",
        "volumeNum",
        "liquidityNum",
        "active",
    ]
].copy()

table.columns = [
    "Question",
    "24H Volume",
    "Total Volume",
    "Liquidity",
    "Active",
]

st.subheader("📋 Markets")

st.dataframe(
    table,
    hide_index=True,
    use_container_width=True,
)

# ==========================================================
# Charts
# ==========================================================

st.divider()

left, right = st.columns(2)

with left:

    st.subheader("Top 20 • 24H Volume")

    top = df.nlargest(20, "volume24hr")

    st.bar_chart(
        top.set_index("question")["volume24hr"]
    )

with right:

    st.subheader("Top 20 • Total Volume")

    top = df.nlargest(20, "volumeNum")

    st.bar_chart(
        top.set_index("question")["volumeNum"]
    )

# ==========================================================
# Liquidity
# ==========================================================

st.divider()

st.subheader("💧 Highest Liquidity")

top = df.nlargest(20, "liquidityNum")

st.bar_chart(
    top.set_index("question")["liquidityNum"]
)

# ==========================================================
# Footer
# ==========================================================

st.divider()

st.caption(f"Showing {len(df):,} markets")
footer()