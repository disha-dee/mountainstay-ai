import streamlit as st

from ai.business_health import BusinessHealth
from utils.health_score import calculate_health_score
from components.gauge import health_gauge

st.set_page_config(
    page_title="Business Health",
    page_icon="💼",
    layout="wide",
)

st.title("💼 Business Health Dashboard")
st.caption("AI-powered executive dashboard for MountainStay AI")

if "business_health" not in st.session_state:
    st.session_state.business_health = None


@st.cache_data(show_spinner=False)
def load_report():
    health = BusinessHealth()
    return health.generate_report()


if st.button(
    "🔄 Generate Business Health Report",
    use_container_width=True,
):
    with st.spinner("Generating AI Report..."):
        st.session_state.business_health = load_report()


if st.session_state.business_health:

    metrics = st.session_state.business_health["metrics"]
    report = st.session_state.business_health["report"]

    row = metrics.iloc[0]

    score, status = calculate_health_score(
        revenue=row["total_revenue"],
        bookings=row["total_bookings"],
        rating=row["average_rating"],
        avg_guests=row["average_guests"],
    )

    st.subheader("📊 Business Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "💰 Revenue",
            f"₹{row['total_revenue']:,.0f}",
        )

    with c2:
        st.metric(
            "📅 Bookings",
            int(row["total_bookings"]),
        )

    with c3:
        st.metric(
            "⭐ Average Rating",
            f"{row['average_rating']:.2f}",
        )

    with c4:
        st.metric(
            "👥 Average Guests",
            f"{row['average_guests']:.1f}",
        )

    st.divider()

    left, right = st.columns([2, 1])

    with left:
        st.plotly_chart(
            health_gauge(score),
            use_container_width=True,
        )

    with right:

        st.metric(
            "Business Status",
            status,
        )

        st.metric(
            "Health Score",
            f"{score}/100",
        )

        st.info(
            """
Business Health Score is calculated using:

• Revenue
• Total Bookings
• Guest Rating
• Average Guests
"""
        )

    st.divider()

    st.subheader("🤖 AI Executive Report")

    st.markdown(report)