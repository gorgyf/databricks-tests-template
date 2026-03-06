import pytest
from pyspark.sql import SparkSession


@pytest.fixture(scope="session")
def spark():
    spark = (
        SparkSession.builder
        .appName("pytest-pyspark")
        .master("local[*]")
        .config("spark.sql.warehouse.dir", "/tmp/spark-warehouse")
        .getOrCreate()
    )

    # create schema
    spark.sql(f"CREATE DATABASE IF NOT EXISTS myschema")

    # write some sample data
    data = [
        {"key": 1, "value": "myvalue"},
        {"key": 1, "value": "myvalue2"},
    ]
    df = spark.createDataFrame(data)
    df.write.mode("overwrite").saveAsTable("myschema.mytable")

    yield spark
    spark.stop()


def test_save_and_read_table(spark):
    result_df = spark.table("myschema.mytable")

    result = {row["value"] for row in result_df.collect()}

    assert result == {"myvalue", "myvalue2"}
