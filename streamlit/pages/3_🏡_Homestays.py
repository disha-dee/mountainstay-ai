import streamlit as st
import plotly.express as px

from utils.config import page
from utils.database import run_query
from utils.queries import HOMESTAY_QUERY

from components.sidebar import render_sidebar
from components.tables import show_table
from components.footer import footer

page()
render_sidebar()

st.title("🏡 Homestay Performance")

df = run_query(HOMESTAY_QUERY)

fig = px.bar(
    df,
    x="homestay",
    y="total_revenue",
    color="homestay",
    title="Revenue by Homestay"
)

st.plotly_chart(fig, width="stretch")

show_table(df)

footer()