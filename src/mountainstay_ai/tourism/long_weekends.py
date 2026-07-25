import pandas as pd


def add_long_weekends(calendar: pd.DataFrame):

    calendar = calendar.copy()

    calendar["weekday"] = calendar["date"].dt.day_name()

    calendar["is_long_weekend"] = False

    for i in range(len(calendar)):

        holiday = calendar.loc[i, "is_holiday"]
        weekday = calendar.loc[i, "weekday"]

        # Friday Holiday
        if holiday and weekday == "Friday":
            calendar.loc[i:i+2, "is_long_weekend"] = True

        # Monday Holiday
        elif holiday and weekday == "Monday":
            calendar.loc[max(i-2, 0):i, "is_long_weekend"] = True

    return calendar