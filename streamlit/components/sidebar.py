import streamlit as st


def render_sidebar():
    st.sidebar.image("streamlit/assets/logo.png", use_container_width=True)

    st.sidebar.title("🏔️ MountainStay AI")

    st.sidebar.markdown("---")

    st.sidebar.success("Databricks Connected")

    st.sidebar.info(
        """
AI Powered Homestay Analytics

• Tourism
• Weather
• Revenue
• AI Insights
"""
    )

    st.sidebar.markdown("---")

    st.sidebar.caption("Version 1.0")