import streamlit as st
import plotly.express as px

from components.footer import footer

from utils.cache import get_correlation

# =====================================================
# Load
# =====================================================

corr = get_correlation()

st.title("🔗 Correlation Engine")

st.caption("Relationship between Narrative Factors")

st.divider()

if corr.empty:

    st.warning("correlation_matrix.csv not found.")

    st.stop()

# =====================================================
# Heatmap
# =====================================================

fig = px.imshow(

    corr,

    text_auto=".2f",

    color_continuous_scale="RdBu_r",

    origin="lower",

    aspect="auto",

)

st.plotly_chart(

    fig,

    use_container_width=True

)

# =====================================================
# Matrix
# =====================================================

st.subheader("Correlation Matrix")

st.dataframe(

    corr,

    use_container_width=True

)
footer()