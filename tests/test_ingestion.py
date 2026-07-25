from mountainstay_ai.ingestion.bookings import load_bookings
from mountainstay_ai.ingestion.weather import load_weather

bookings = load_bookings()
weather = load_weather()

bookings.show(5)
weather.show(5)