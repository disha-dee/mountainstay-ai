import streamlit as st


def show_kpis(
    total_bookings,
    total_revenue,
    avg_rating,
    avg_guests,
):
    st.markdown("### 📊 Business Overview")

    c1, c2, c3, c4 = st.columns(4, gap="medium")

    with c1:
        st.metric(
            label="🏨 Total Bookings",
            value=f"{total_bookings:,}",
            delta="Active"
        )

    with c2:
        st.metric(
            label="💰 Revenue",
            value=f"₹{total_revenue:,.0f}",
            delta="Total Earnings"
        )

    with c3:
        st.metric(
            label="⭐ Average Rating",
            value=f"{avg_rating:.2f}",
            delta="Guest Reviews"
        )

    with c4:
        st.metric(
            label="👥 Average Guests",
            value=f"{avg_guests:.2f}",
            delta="Per Booking"
        )

    st.divider()