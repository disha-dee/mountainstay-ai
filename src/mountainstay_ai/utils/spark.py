from pyspark.sql import SparkSession


def get_spark(app_name: str = "MountainStayAI") -> SparkSession:
    """
    Create and return a SparkSession.
    """
    spark = (
        SparkSession.builder
        .appName(app_name)
        .getOrCreate()
    )

    return spark