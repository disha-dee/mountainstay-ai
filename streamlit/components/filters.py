import streamlit as st


def season_filter(df):

    seasons = sorted(df["tourism_season"].unique())

    selected = st.sidebar.multiselect(
        "Tourism Season",
        seasons,
        default=seasons
    )

    return df[df["tourism_season"].isin(selected)]


def area_filter(df):

    areas = sorted(df["area"].unique())

    selected = st.sidebar.multiselect(
        "Area",
        areas,
        default=areas
    )

    return df[df["area"].isin(selected)]