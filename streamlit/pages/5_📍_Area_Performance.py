import streamlit as st

from utils.config import page
from utils.database import run_query
from utils.queries import AREA_QUERY

from components.sidebar import render_sidebar
from components.charts import area_chart
from components.tables import show_table
from components.footer import footer

page()
render_sidebar()

st.title("📍 Area Performance")

df = run_query(AREA_QUERY)

area_chart(df)

show_table(df)

footer()