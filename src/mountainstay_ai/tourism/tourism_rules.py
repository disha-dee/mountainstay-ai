import pandas as pd


def get_tourism_rules(date):
    """
    Returns tourism business information for Nainital.
    """

    date = pd.to_datetime(date)

    month = date.month
    day = date.day

    info = {
        "season": "Pleasant",
        "tourism_season": "Normal",
        "summer_vacation": False,
        "winter_vacation": False,
        "demand_score": 50,
        "price_multiplier": 1.0,
    }

    # -----------------------------
    # Peak Summer
    # 15 May - 30 June
    # -----------------------------

    if (month == 5 and day >= 15) or month == 6:

        info["season"] = "Summer"
        info["tourism_season"] = "Peak Summer"
        info["summer_vacation"] = True

        info["demand_score"] += 30
        info["price_multiplier"] = 1.40

    # -----------------------------
    # Monsoon
    # 1 July - 31 August
    # -----------------------------

    elif month in [7, 8]:

        info["season"] = "Monsoon"
        info["tourism_season"] = "Off Season"

        info["demand_score"] -= 20
        info["price_multiplier"] = 0.80

    # -----------------------------
    # Autumn
    # September
    # -----------------------------

    elif month == 9:

        info["season"] = "Autumn"
        info["tourism_season"] = "Pleasant Weather"

        info["demand_score"] += 5

    # -----------------------------
    # Festival Season
    # October - Mid November
    # -----------------------------

    elif month == 10 or (month == 11 and day <= 15):

        info["season"] = "Autumn"
        info["tourism_season"] = "Festival Season"

        info["demand_score"] += 20
        info["price_multiplier"] = 1.25

    # -----------------------------
    # Winter Tourism
    # 20 Dec - 5 Jan
    # -----------------------------

    elif (month == 12 and day >= 20) or (month == 1 and day <= 5):

        info["season"] = "Winter"
        info["tourism_season"] = "Winter Rush"

        info["winter_vacation"] = True

        info["demand_score"] += 30
        info["price_multiplier"] = 1.50

    elif month in [1, 2]:

        info["season"] = "Winter"

    return info