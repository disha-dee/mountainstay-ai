import streamlit as st
import pandas as pd


def revenue_chart(df: pd.DataFrame):
    """Revenue chart."""

    if df.empty:
        return

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) == 0:
        return

    x = df.columns[0]
    y = numeric_cols[0]

    st.subheader("💰 Revenue")

    st.bar_chart(
        df.set_index(x)[y],
        width="stretch"
    )


def demand_chart(df: pd.DataFrame):
    """Demand chart."""

    if df.empty:
        return

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) < 2:
        return

    x = df.columns[0]
    y = numeric_cols[1]

    st.subheader("📈 Demand")

    st.line_chart(
        df.set_index(x)[y],
        width="stretch"
    )


def area_chart(df: pd.DataFrame):
    """Area performance."""

    if df.empty:
        return

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) == 0:
        return

    x = df.columns[0]
    y = numeric_cols[0]

    st.subheader("📍 Area Performance")

    st.bar_chart(
        df.set_index(x)[y],
        width="stretch"
    )


def booking_source_chart(df: pd.DataFrame):
    """Booking source chart."""

    if df.empty:
        return

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) == 0:
        return

    x = df.columns[0]
    y = numeric_cols[0]

    st.subheader("📊 Booking Sources")

    st.bar_chart(
        df.set_index(x)[y],
        width="stretch"
    )


def create_chart(df: pd.DataFrame):
    """AI Assistant automatic chart."""

    if df.empty:
        return

    if len(df.columns) < 2:
        return

    first = df.columns[0]
    second = df.columns[1]

    if pd.api.types.is_numeric_dtype(df[second]):

        st.subheader("📊 Visualization")

        st.bar_chart(
            df.set_index(first)[second],
            width="stretch"
        )

    elif pd.api.types.is_datetime64_any_dtype(df[first]):

        st.subheader("📈 Trend")

        st.line_chart(
            df.set_index(first)[second],
            width="stretch"
        )