import pandas as pd


def get_business_info(date):
    """
    Returns business information for a given date.
    """

    date = pd.to_datetime(date)
    month = date.month

    info = {
        "season": "Pleasant",
        "tourism_season": "Normal",
        "summer_vacation": False,
        "winter_vacation": False,
        "demand_level": "Medium",
        "price_multiplier": 1.00,
    }

    # Peak Summer
    if month in [4, 5, 6]:
        info["season"] = "Summer"
        info["tourism_season"] = "Peak Summer"
        info["summer_vacation"] = True
        info["demand_level"] = "Very High"
        info["price_multiplier"] = 1.40

    # Monsoon
    elif month in [7, 8]:
        info["season"] = "Monsoon"
        info["tourism_season"] = "Off Season"
        info["demand_level"] = "Low"
        info["price_multiplier"] = 0.80

    # Winter Tourism
    elif month == 12:
        info["season"] = "Winter"
        info["tourism_season"] = "Winter Tourism"
        info["winter_vacation"] = True
        info["demand_level"] = "High"
        info["price_multiplier"] = 1.30

    elif month in [1, 2]:
        info["season"] = "Winter"

    return info