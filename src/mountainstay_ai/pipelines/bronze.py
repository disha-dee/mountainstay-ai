from mountainstay_ai.utils.spark import get_spark
from mountainstay_ai.utils.logger import get_logger


logger = get_logger(__name__)


def run():
    logger.info("Starting Bronze Pipeline...")

    spark = get_spark("BronzePipeline")

    spark.sql("USE CATALOG datamodelling")
    spark.sql("USE SCHEMA default")

    bookings_df = spark.table("bookings")

    logger.info("Loaded %s records", bookings_df.count())

    bookings_df.write.mode("overwrite").saveAsTable("bronze_bookings")

    logger.info("Bronze table created successfully.")

    bookings_df.show(5)

    logger.info("Bronze Pipeline completed.")


if __name__ == "__main__":
    run()