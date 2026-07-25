import pandas as pd


def get_local_events(year: int) -> pd.DataFrame:
    """
    Local tourism events in Nainital.
    Dates are approximate recurring periods.
    """

    events = [

        # New Year Tourism
        {
            "start_date": f"{year}-01-01",
            "end_date": f"{year}-01-03",
            "event_name": "New Year Tourism",
            "event_importance": "High",
        },

        # Summer Tourism Festival
        {
            "start_date": f"{year}-05-20",
            "end_date": f"{year}-06-10",
            "event_name": "Summer Tourism Festival",
            "event_importance": "High",
        },

        # Nanda Devi Mahotsav
        {
            "start_date": f"{year}-09-20",
            "end_date": f"{year}-09-27",
            "event_name": "Nanda Devi Mahotsav",
            "event_importance": "High",
        },

        # Christmas & Winter Carnival
        {
            "start_date": f"{year}-12-24",
            "end_date": f"{year}-12-31",
            "event_name": "Christmas & Winter Carnival",
            "event_importance": "High",
        },
    ]

    rows = []

    for event in events:

        dates = pd.date_range(
            event["start_date"],
            event["end_date"]
        )

        for date in dates:

            rows.append(
                {
                    "date": date,
                    "local_event": event["event_name"],
                    "event_importance": event["event_importance"],
                }
            )

    return pd.DataFrame(rows)