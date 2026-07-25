from pathlib import Path
import random

import pandas as pd


# ============================================
# Load Tourism Calendar
# ============================================

calendar = pd.read_csv(
    "data/raw/tourism_calendar.csv",
    parse_dates=["date"]
)

# ============================================
# Homestays
# ============================================

homestays = [
    "Mountain Nest",
    "Pine View Homestay",
    "Himalayan Retreat",
    "Lake Breeze Stay",
    "Oak Valley"
]

areas = [
    "Mall Road",
    "Snow View",
    "Ayarpatta",
    "Tallital",
    "Mallital"
]

booking_sources = [
    "Booking.com",
    "Airbnb",
    "Direct"
]

rows = []

# ============================================
# Generate Bookings
# ============================================

for booking_number in range(1, 10001):

    # Pick one day from tourism calendar
    day = calendar.sample(1).iloc[0]

    booking_date = day["date"]

    demand = day["demand_level"]

    multiplier = day["price_multiplier"]

    # Stay length
    nights = random.randint(1, 5)

    checkout = booking_date + pd.Timedelta(days=nights)

    # Guests based on demand
    if demand == "Very High":
        guests = random.randint(3, 6)

    elif demand == "High":
        guests = random.randint(2, 5)

    elif demand == "Medium":
        guests = random.randint(2, 4)

    else:
        guests = random.randint(1, 3)

    # Base room price
    base_price = random.randint(2500, 5500)

    room_price = int(base_price * multiplier)

    # Rating
    if demand == "Very High":
        rating = round(random.uniform(4.4, 5.0), 1)

    elif demand == "High":
        rating = round(random.uniform(4.2, 4.8), 1)

    elif demand == "Medium":
        rating = round(random.uniform(3.8, 4.5), 1)

    else:
        rating = round(random.uniform(3.4, 4.2), 1)

    # Booking Source
    if demand == "Very High":

        booking_source = random.choices(
            ["Booking.com", "Airbnb", "Direct"],
            weights=[45, 20, 35],
        )[0]

    else:

        booking_source = random.choice(
            booking_sources
        )

    rows.append(
        {
            "booking_id": f"BK{booking_number:06d}",
            "homestay": random.choice(homestays),
            "area": random.choice(areas),
            "booking_date": booking_date.date(),
            "check_out": checkout.date(),
            "guests": guests,
            "room_price": room_price,
            "rating": rating,
            "booking_source": booking_source,

            # Business Columns
            "season": day["season"],
            "tourism_season": day["tourism_season"],
            "holiday": day["holiday_name"],
            "local_event": day["local_event"],
            "demand_level": day["demand_level"],
            "demand_score": day["demand_score"],
            "price_multiplier": day["price_multiplier"],
        }
    )


# ============================================
# Save CSV
# ============================================

df = pd.DataFrame(rows)

output = Path("data/raw/bookings.csv")

df.to_csv(
    output,
    index=False,
)

print(df.head())

print()

print("Generated", len(df), "Bookings")

print(f"\nSaved to {output}")