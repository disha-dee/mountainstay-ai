from pathlib import Path

# Project Root
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Data Paths
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw"

# Raw Files
BOOKINGS_FILE = RAW_DATA_PATH / "bookings.csv"
WEATHER_FILE = RAW_DATA_PATH / "weather.csv"

# Databricks Tables
BRONZE_BOOKINGS = "datamodelling.default.bronze_bookings"
BRONZE_WEATHER = "datamodelling.default.bronze_weather"

SILVER_BOOKINGS = "datamodelling.default.silver_bookings"
SILVER_WEATHER = "datamodelling.default.silver_weather"

GOLD_TOURISM = "datamodelling.default.gold_tourism_insights"
GOLD_HOMESTAY = "datamodelling.default.gold_homestay_performance"
GOLD_AREA = "datamodelling.default.gold_area_performance"
GOLD_BOOKING_SOURCE = "datamodelling.default.gold_booking_source"
GOLD_WEATHER = "datamodelling.default.gold_weather"