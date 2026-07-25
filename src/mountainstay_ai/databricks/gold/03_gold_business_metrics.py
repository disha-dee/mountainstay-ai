# Databricks notebook source

spark.sql("USE CATALOG datamodelling")
spark.sql("USE SCHEMA default")

from pyspark.sql.functions import (
    count,
    sum,
    avg,
    round,
    desc
)

# Read Silver Layer
silver_df = spark.table("silver_bookings")

display(silver_df)

# ==========================================================
# GOLD - HOMESTAY PERFORMANCE
# ==========================================================

gold_homestay = (
    silver_df
    .groupBy("homestay")
    .agg(
        count("*").alias("total_bookings"),
        round(sum("total_revenue"), 2).alias("total_revenue"),
        round(avg("rating"), 2).alias("avg_rating"),
        round(avg("room_price"), 2).alias("avg_room_price")
    )
    .orderBy(desc("total_revenue"))
)

display(gold_homestay)

gold_homestay.write \
    .mode("overwrite") \
    .saveAsTable("gold_homestay_performance")


# ==========================================================
# GOLD - AREA PERFORMANCE
# ==========================================================

gold_area = (
    silver_df
    .groupBy("area")
    .agg(
        count("*").alias("total_bookings"),
        round(sum("total_revenue"), 2).alias("total_revenue"),
        round(avg("rating"), 2).alias("average_rating"),
        round(avg("room_price"), 2).alias("average_room_price")
    )
    .orderBy(desc("total_revenue"))
)

display(gold_area)

gold_area.write \
    .mode("overwrite") \
    .saveAsTable("gold_area_performance")


# ==========================================================
# GOLD - BOOKING SOURCE
# ==========================================================

gold_source = (
    silver_df
    .groupBy("booking_source")
    .agg(
        count("*").alias("bookings"),
        round(sum("total_revenue"), 2).alias("revenue")
    )
    .orderBy(desc("revenue"))
)

display(gold_source)

gold_source.write \
    .mode("overwrite") \
    .saveAsTable("gold_booking_source")


# ==========================================================
# GOLD - MONTHLY REVENUE
# ==========================================================

gold_monthly = (
    silver_df
    .groupBy(
        "booking_year",
        "booking_month"
    )
    .agg(
        round(sum("total_revenue"), 2).alias("monthly_revenue")
    )
    .orderBy(
        "booking_year",
        "booking_month"
    )
)

display(gold_monthly)

gold_monthly.write \
    .mode("overwrite") \
    .saveAsTable("gold_monthly_revenue")


# ==========================================================
# GOLD - WEEKEND PERFORMANCE
# ==========================================================

gold_weekend = (
    silver_df
    .groupBy("is_weekend")
    .agg(
        count("*").alias("bookings"),
        round(sum("total_revenue"), 2).alias("revenue")
    )
)

display(gold_weekend)

gold_weekend.write \
    .mode("overwrite") \
    .saveAsTable("gold_weekend_performance")


print("✅ Gold layer created successfully!")