def read_table(spark, table: str):
    result_df = spark.table(table)
    result = {row["value"] for row in result_df.collect()}
    return result


def run_sql(spark, sql: str):
    result_df = spark.sql(sql)
    result = {row["value"] for row in result_df.collect()}
    return result
