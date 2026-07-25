import streamlit as st

from utils.config import page
from utils.database import run_query
from utils.queries import BOOKING_SOURCE_QUERY

from components.sidebar import render_sidebar
from components.charts import booking_source_chart
from components.tables import show_table
from components.footer import footer

page()
render_sidebar()

st.title("📈 Booking Sources")

df = run_query(BOOKING_SOURCE_QUERY)

booking_source_chart(df)

show_table(df)

footer()