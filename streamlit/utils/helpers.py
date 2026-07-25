import pandas as pd


def format_currency(value):

    return f"₹{value:,.0f}"


def format_number(value):

    return f"{value:,}"


def average(series: pd.Series):

    return round(series.mean(), 2)