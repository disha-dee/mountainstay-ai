import streamlit as st

from utils.config import page
from utils.database import run_query
from utils.queries import TOURISM_QUERY

from components.sidebar import render_sidebar
from components.charts import revenue_chart, demand_chart
from components.tables import show_table
from components.footer import footer

page()
render_sidebar()

st.title("📊 Tourism Analytics")

df = run_query(TOURISM_QUERY)

left,right = st.columns(2)

with left:
    revenue_chart(df)

with right:
    demand_chart(df)

st.subheader("Tourism Data")
show_table(df)

footer()