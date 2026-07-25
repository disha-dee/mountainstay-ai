from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

fake = Faker("en_IN")

areas = [
    "Mall Road",
    "Tallital",
    "Mallital",
    "Ayarpatta",
    "Snow View"
]

homestays = [
    "Pine View Homestay",
    "Lake Breeze Stay",
    "Mountain Nest",
    "Oak Valley",
    "Himalayan Retreat"
]

records = []

for i in range(10000):

    booking_date = fake.date_between(
        start_date="-1y",
        end_date="today"
    )

    stay = random.randint(1, 4)

    check_out = booking_date + timedelta(days=stay)

    records.append({
        "booking_id": f"BK{i+1:06}",
        "homestay": random.choice(homestays),
        "area": random.choice(areas),
        "booking_date": booking_date,
        "check_out": check_out,
        "guests": random.randint(1,6),
        "room_price": random.randint(1800,6500),
        "rating": round(random.uniform(3.5,5.0),1),
        "booking_source": random.choice([
            "Airbnb",
            "Booking.com",
            "Direct"
        ])
    })

df = pd.DataFrame(records)

df.to_csv(
    "data/raw/bookings.csv",
    index=False
)

print(df.head())
print()
print(f"Generated {len(df)} bookings")