# Databricks notebook source
df = spark.table("datamodelling.default.bookings")

display(df)

# COMMAND ----------

df.count()

# COMMAND ----------

df.printSchema()


# COMMAND ----------

display(df.describe())