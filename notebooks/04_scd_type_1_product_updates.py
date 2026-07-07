# Databricks notebook source

# COMMAND ----------

from delta.tables import DeltaTable
from pyspark.sql.functions import col, current_timestamp, to_date

dbutils.widgets.text("source_path", "/FileStore/data_engineering_portfolio/ecommerce/raw")
dbutils.widgets.text("silver_path", "/FileStore/data_engineering_portfolio/ecommerce/silver")

source_path = dbutils.widgets.get("source_path")
silver_path = dbutils.widgets.get("silver_path")
silver_products_path = f"{silver_path}/silver_products"

# COMMAND ----------

updates = (
    spark.read.option("header", "true")
    .csv(f"{source_path}/product_updates.csv")
    .select(
        col("product_id"),
        col("product_name"),
        col("category"),
        col("list_price").cast("decimal(10,2)"),
        col("active_flag"),
        to_date(col("update_date")).alias("update_date"),
    )
    .withColumn("silver_load_timestamp", current_timestamp())
)

# COMMAND ----------

# SCD Type 1 overwrites the old product value with the latest value.
target = DeltaTable.forPath(spark, silver_products_path)
(
    target.alias("t")
    .merge(updates.alias("s"), "t.product_id = s.product_id")
    .whenMatchedUpdate(
        set={
            "product_name": "s.product_name",
            "category": "s.category",
            "list_price": "s.list_price",
            "active_flag": "s.active_flag",
            "silver_load_timestamp": "s.silver_load_timestamp",
        }
    )
    .whenNotMatchedInsertAll()
    .execute()
)

# COMMAND ----------

spark.read.format("delta").load(silver_products_path).orderBy("product_id").show()
