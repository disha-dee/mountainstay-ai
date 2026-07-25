import streamlit as st


@st.cache_data(ttl=300)
def cache_dataframe(df):
    return df