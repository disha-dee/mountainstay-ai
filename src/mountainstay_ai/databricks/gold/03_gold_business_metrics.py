# Databricks notebook source
spark.sql("USE CATALOG datamodelling")
spark.sql("USE SCHEMA default")

silver_df = spark.table("silver_bookings")

display(silver_df)

# COMMAND ----------

from pyspark.sql.functions import *

gold_homestay = (
    silver_df
    .groupBy("homestay")
    .agg(
        count("*").alias("total_bookings"),
        round(sum("total_revenue"),2).alias("total_revenue"),
        round(avg("rating"),2).alias("avg_rating"),
        round(avg("room_price"),2).alias("avg_room_price")
    )
    .orderBy(desc("total_revenue"))
)

display(gold_homestay)

# COMMAND ----------

gold_homestay.write.mode("overwrite").saveAsTable("gold_homestay_performance")

# COMMAND ----------

gold_area = (
    silver_df
    .groupBy("area")
    .agg(
        count("*").alias("bookings"),
        round(sum("total_revenue"),2).alias("revenue"),
        round(avg("rating"),2).alias("rating")
    )
    .orderBy(desc("revenue"))
)

display(gold_area)

# COMMAND ----------

gold_area.write.mode("overwrite").saveAsTable("gold_area_performance")

# COMMAND ----------

gold_source = (
    silver_df
    .groupBy("booking_source")
    .agg(
        count("*").alias("bookings"),
        round(sum("total_revenue"),2).alias("revenue")
    )
    .orderBy(desc("revenue"))
)

display(gold_source)

# COMMAND ----------

gold_source.write.mode("overwrite").saveAsTable("gold_booking_source")

# COMMAND ----------

gold_monthly = (
    silver_df
    .groupBy(
        "booking_year",
        "booking_month"
    )
    .agg(
        round(sum("total_revenue"),2).alias("monthly_revenue")
    )
    .orderBy(
        "booking_year",
        "booking_month"
    )
)

display(gold_monthly)

# COMMAND ----------

gold_area = (
    silver_df
    .groupBy("area")
    .agg(
        count("*").alias("total_bookings"),
        round(sum("total_revenue"),2).alias("total_revenue"),
        round(avg("rating"),2).alias("average_rating"),
        round(avg("room_price"),2).alias("average_room_price")
    )
    .orderBy(desc("total_revenue"))
)

display(gold_area)

gold_source.write.mode("overwrite").saveAsTable("gold_booking_source")

# COMMAND ----------

gold_source = (
    silver_df
    .groupBy("booking_source")
    .agg(
        count("*").alias("bookings"),
        round(sum("total_revenue"),2).alias("revenue")
    )
    .orderBy(desc("revenue"))
)

display(gold_source)

gold_source.write.mode("overwrite").saveAsTable("gold_booking_source")

# COMMAND ----------

gold_weekend = (
    silver_df
    .groupBy("is_weekend")
    .agg(
        count("*").alias("bookings"),
        round(sum("total_revenue"),2).alias("revenue")
    )
)

display(gold_weekend)
gold_source.write.mode("overwrite").saveAsTable("gold_booking_source")