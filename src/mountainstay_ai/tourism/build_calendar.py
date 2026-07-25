import pandas as pd

from mountainstay_ai.tourism.holiday_calendar import get_indian_holidays
from mountainstay_ai.tourism.tourism_rules import get_tourism_rules
from mountainstay_ai.tourism.long_weekends import add_long_weekends
from mountainstay_ai.tourism.local_events import get_local_events

YEAR = 2026

# ======================================
# Create Calendar
# ======================================

calendar = pd.DataFrame(
    {
        "date": pd.date_range(
            start=f"{YEAR}-01-01",
            end=f"{YEAR}-12-31",
            freq="D",
        )
    }
)

# ======================================
# Tourism Rules
# ======================================

business = calendar["date"].apply(get_tourism_rules)
business = business.apply(pd.Series)

calendar = pd.concat(
    [calendar, business],
    axis=1,
)

# ======================================
# Indian Holidays
# ======================================

holiday_df = get_indian_holidays(YEAR)

calendar = calendar.merge(
    holiday_df,
    on="date",
    how="left",
)

calendar["holiday_name"] = calendar["holiday_name"].fillna("None")
calendar["is_holiday"] = calendar["is_holiday"].fillna(False)

# ======================================
# Local Events
# ======================================

event_df = get_local_events(YEAR)

calendar = calendar.merge(
    event_df,
    on="date",
    how="left",
)

calendar["local_event"] = calendar["local_event"].fillna("None")
calendar["event_importance"] = calendar["event_importance"].fillna("None")

# ======================================
# Weekday
# ======================================

calendar["weekday"] = calendar["date"].dt.day_name()

calendar["is_weekend"] = calendar["weekday"].isin(
    ["Saturday", "Sunday"]
)

# ======================================
# Long Weekends
# ======================================

calendar = add_long_weekends(calendar)

# ======================================
# Demand Score
# ======================================

calendar.loc[
    calendar["is_weekend"],
    "demand_score"
] += 10

calendar.loc[
    calendar["is_holiday"],
    "demand_score"
] += 15

calendar.loc[
    calendar["is_long_weekend"],
    "demand_score"
] += 20

calendar.loc[
    calendar["local_event"] != "None",
    "demand_score"
] += 20

# ======================================
# Demand Level
# ======================================

calendar["demand_level"] = "Medium"

calendar.loc[
    calendar["demand_score"] >= 90,
    "demand_level",
] = "Very High"

calendar.loc[
    (calendar["demand_score"] >= 70)
    & (calendar["demand_score"] < 90),
    "demand_level",
] = "High"

calendar.loc[
    calendar["demand_score"] < 50,
    "demand_level",
] = "Low"

# ======================================
# Price Multiplier
# ======================================

calendar.loc[
    calendar["demand_level"] == "Very High",
    "price_multiplier",
] = 1.50

calendar.loc[
    calendar["demand_level"] == "High",
    "price_multiplier",
] = 1.30

calendar.loc[
    calendar["demand_level"] == "Medium",
    "price_multiplier",
] = 1.00

calendar.loc[
    calendar["demand_level"] == "Low",
    "price_multiplier",
] = 0.80

# ======================================
# Save CSV
# ======================================

calendar.to_csv(
    "data/raw/tourism_calendar.csv",
    index=False,
)

# ======================================
# Preview
# ======================================

print("\n========== TOURISM CALENDAR ==========\n")
print(calendar.head())

print("\nShape:", calendar.shape)

print("\n========== LOCAL EVENTS ==========\n")
print(
    calendar[
        calendar["local_event"] != "None"
    ][
        [
            "date",
            "local_event",
            "event_importance",
        ]
    ].head(30)
)

print("\n========== HOLIDAYS ==========\n")
print(
    calendar[
        calendar["is_holiday"]
    ][
        [
            "date",
            "holiday_name",
        ]
    ]
)

print("\n========== LONG WEEKENDS ==========\n")
print(
    calendar[
        calendar["is_long_weekend"]
    ][
        [
            "date",
            "weekday",
            "holiday_name",
        ]
    ]
)

print("\n========== VERY HIGH DEMAND ==========\n")
print(
    calendar[
        calendar["demand_level"] == "Very High"
    ][
        [
            "date",
            "tourism_season",
            "holiday_name",
            "local_event",
            "demand_score",
            "price_multiplier",
        ]
    ].head(20)
)

print("\n✅ Tourism Calendar saved successfully!")