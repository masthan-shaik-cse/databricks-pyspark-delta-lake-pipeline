# Databricks notebook source

# COMMAND ----------

from delta.tables import DeltaTable
from pyspark.sql.functions import col, current_timestamp, lit, to_date

dbutils.widgets.text("source_path", "/FileStore/data_engineering_portfolio/ecommerce/raw")
dbutils.widgets.text("silver_path", "/FileStore/data_engineering_portfolio/ecommerce/silver")

source_path = dbutils.widgets.get("source_path")
silver_path = dbutils.widgets.get("silver_path")
history_path = f"{silver_path}/dim_customer_history"

# COMMAND ----------

current_customers = (
    spark.read.format("delta")
    .load(f"{silver_path}/silver_customers")
    .select("customer_id", "customer_name", "city", "state")
    .withColumn("effective_start_date", lit("2025-01-01").cast("date"))
    .withColumn("effective_end_date", lit(None).cast("date"))
    .withColumn("is_current", lit(True))
    .withColumn("history_load_timestamp", current_timestamp())
)

current_customers.write.format("delta").mode("overwrite").save(history_path)

changes = (
    spark.read.option("header", "true")
    .csv(f"{source_path}/customer_address_changes.csv")
    .select(
        col("customer_id"),
        col("city"),
        col("state"),
        to_date(col("change_date")).alias("change_date"),
    )
)

# COMMAND ----------

# SCD Type 2 keeps old rows and marks the latest row as current.
target = DeltaTable.forPath(spark, history_path)
(
    target.alias("t")
    .merge(
        changes.alias("s"),
        "t.customer_id = s.customer_id AND t.is_current = true AND (t.city <> s.city OR t.state <> s.state)",
    )
    .whenMatchedUpdate(
        set={
            "effective_end_date": "date_sub(s.change_date, 1)",
            "is_current": "false",
            "history_load_timestamp": "current_timestamp()",
        }
    )
    .execute()
)

new_history_rows = (
    changes.join(current_customers.select("customer_id", "customer_name"), "customer_id", "left")
    .withColumn("effective_start_date", col("change_date"))
    .withColumn("effective_end_date", lit(None).cast("date"))
    .withColumn("is_current", lit(True))
    .withColumn("history_load_timestamp", current_timestamp())
    .select(
        "customer_id",
        "customer_name",
        "city",
        "state",
        "effective_start_date",
        "effective_end_date",
        "is_current",
        "history_load_timestamp",
    )
)

new_history_rows.write.format("delta").mode("append").save(history_path)

# COMMAND ----------

spark.read.format("delta").load(history_path).orderBy("customer_id", "effective_start_date").show()
