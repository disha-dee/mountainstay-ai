import streamlit as st
import plotly.express as px

from utils.database import run_query
from components.sidebar import render_sidebar

st.set_page_config(
    page_title="Weather",
    page_icon="🌦️",
    layout="wide"
)

render_sidebar()

st.title("🌦️ Weather Analytics")

df = run_query("""
SELECT *
FROM gold_weather
ORDER BY weather_time
""")

st.dataframe(df, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    fig = px.line(
        df,
        x="weather_time",
        y="temperature",
        markers=True,
        title="Temperature"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.line(
        df,
        x="weather_time",
        y="humidity",
        markers=True,
        title="Humidity"
    )

    st.plotly_chart(fig, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    fig = px.bar(
        df,
        x="weather_condition",
        y="rain",
        title="Rain by Weather Condition"
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:
    fig = px.scatter(
        df,
        x="temperature",
        y="humidity",
        color="weather_condition",
        title="Temperature vs Humidity"
    )

    st.plotly_chart(fig, use_container_width=True)