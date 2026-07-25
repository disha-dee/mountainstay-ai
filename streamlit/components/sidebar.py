import streamlit as st


def render_sidebar():
    st.sidebar.image("streamlit/assets/logo.png", width="stretch")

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