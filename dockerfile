FROM apache/spark:4.0.1

USER root

# Install Python dependencies
RUN pip install --no-cache-dir pytest pyspark

# delta-spark, pyarrow?

# Create working directory
WORKDIR /app

# Copy project
COPY . /app

# Spark warehouse location
ENV SPARK_SQL_WAREHOUSE_DIR=/tmp/spark-warehouse

# Use Derby for the Hive metastore (local)
ENV HIVE_METASTORE_DB=/tmp/metastore_db

# CMD ["pytest", "-v"]
