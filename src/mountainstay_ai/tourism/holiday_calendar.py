import holidays
import pandas as pd


def get_indian_holidays(year: int) -> pd.DataFrame:
    """
    Returns all official Indian public holidays
    for the given year as a DataFrame.
    """

    india = holidays.India(years=year)

    holiday_df = pd.DataFrame(
        {
            "date": list(india.keys()),
            "holiday_name": list(india.values()),
        }
    )

    holiday_df["date"] = pd.to_datetime(holiday_df["date"])
    holiday_df["is_holiday"] = True

    return holiday_df