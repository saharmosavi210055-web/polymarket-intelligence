import streamlit as st


def metric(

    title,

    value,

    delta=None,

):

    st.metric(

        label=title,

        value=value,

        delta=delta

    )