# Databricks notebook source
spark.sql("USE CATALOG datamodelling")
spark.sql("USE SCHEMA default")

df = spark.table("bookings")

display(df)

# COMMAND ----------

df.printSchema()

# COMMAND ----------

print("Total Records:", df.count())

# COMMAND ----------

from pyspark.sql.functions import (
    col,
    datediff,
    dayofweek,
    when,
    month,
    year,
    date_format
)

# COMMAND ----------

silver_df = (
    df
    .dropDuplicates()
    .withColumn(
        "length_of_stay",
        datediff(col("check_out"), col("booking_date"))
    )
    .withColumn(
        "total_revenue",
        col("room_price") * col("length_of_stay")
    )
    .withColumn(
        "booking_month",
        month("booking_date")
    )
    .withColumn(
        "booking_year",
        year("booking_date")
    )
    .withColumn(
        "day_name",
        date_format("booking_date", "EEEE")
    )
    .withColumn(
        "is_weekend",
        when(
            dayofweek("booking_date").isin([1, 7]),
            True
        ).otherwise(False)
    )
)

display(silver_df)

# COMMAND ----------

(
    silver_df.write
    .mode("overwrite")
    .saveAsTable("silver_bookings")
)

# COMMAND ----------

display(
    spark.table("silver_bookings")
)