import streamlit as st

from utils.config import page
from utils.database import run_query
from utils.queries import HOME_QUERY

from components.sidebar import render_sidebar
from components.kpi_cards import show_kpis
from components.charts import revenue_chart, demand_chart
from components.tables import show_table
from components.footer import footer

page()
render_sidebar()

st.title("🏔️ Executive Dashboard")

df = run_query(HOME_QUERY)

show_kpis(
    int(df["total_bookings"].sum()),
    float(df["total_revenue"].sum()),
    round(df["avg_rating"].mean(),2),
    round(df["avg_guests"].mean(),2),
)

left,right = st.columns(2)

with left:
    revenue_chart(df)

with right:
    demand_chart(df)

st.subheader("Tourism Insights")
show_table(df)

footer()