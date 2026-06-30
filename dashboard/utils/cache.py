import streamlit as st

from dashboard.utils.loader import (
    rankings,
    momentum,
    acceleration,
    intelligence,
    money_flow,
    signals,
    forecast,
    alerts,
    history,
)

from dashboard.utils.loader import correlation

@st.cache_data(ttl=300)
def get_correlation():
    return correlation()

@st.cache_data(ttl=300)

def get_rankings():

    return rankings()


@st.cache_data(ttl=300)

def get_momentum():

    return momentum()


@st.cache_data(ttl=300)

def get_acceleration():

    return acceleration()


@st.cache_data(ttl=300)

def get_intelligence():

    return intelligence()


@st.cache_data(ttl=300)

def get_money_flow():

    return money_flow()


@st.cache_data(ttl=300)

def get_signals():

    return signals()


@st.cache_data(ttl=300)

def get_forecast():

    return forecast()


@st.cache_data(ttl=300)

def get_alerts():

    return alerts()


@st.cache_data(ttl=300)

def get_history():

    return history()