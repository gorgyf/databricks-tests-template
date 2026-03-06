import pytest
import shutil
from pyspark.sql import SparkSession
import os


catalog = "spark_catalog"   # default catalog name
schema = "myschema"


@pytest.fixture(scope="session")
def spark():
    warehouse_dir = "/tmp/spark-warehouse"
    metastore_db = "/tmp/metastore_db"

    # Clean previous test runs
    shutil.rmtree(warehouse_dir, ignore_errors=True)
    shutil.rmtree(metastore_db, ignore_errors=True)
    os.makedirs(warehouse_dir, exist_ok=True)

    spark = (
        SparkSession.builder
        .appName("pytest-pyspark-hive")
        .master("local[*]")
        .enableHiveSupport()  # enable Hive catalog
        .config("spark.sql.warehouse.dir", warehouse_dir)
        .config("javax.jdo.option.ConnectionURL", f"jdbc:derby:;databaseName={metastore_db};create=true")
        .getOrCreate()
    )

    # Create schema
    spark.sql(f"CREATE DATABASE IF NOT EXISTS {catalog}.{schema}")

    # write some sample data
    data = [
        {"key": 1, "value": "myvalue"},
        {"key": 1, "value": "myvalue2"},
    ]
    df = spark.createDataFrame(data)
    df.write.mode("overwrite").saveAsTable(f"{catalog}.{schema}.mytable")

    yield spark
    spark.stop()


def test_read_table(spark):
    result_df = spark.table(f"{catalog}.{schema}.mytable")
    result = {row["value"] for row in result_df.collect()}

    assert result == {"myvalue", "myvalue2"}


def test_sql(spark):
    result_df = spark.sql(f"SELECT * FROM {catalog}.{schema}.mytable")
    result = {row["value"] for row in result_df.collect()}

    assert result == {"myvalue", "myvalue2"}
