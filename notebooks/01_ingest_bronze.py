# Databricks notebook source

# COMMAND ----------

from pyspark.sql.functions import col, current_timestamp, input_file_name, lit, to_date

dbutils.widgets.text("environment", "dev")
dbutils.widgets.text("source_path", "/FileStore/data_engineering_portfolio/ecommerce/raw")
dbutils.widgets.text("bronze_path", "/FileStore/data_engineering_portfolio/ecommerce/bronze")
dbutils.widgets.text("load_date", "2025-04-30")

environment = dbutils.widgets.get("environment")
source_path = dbutils.widgets.get("source_path")
bronze_path = dbutils.widgets.get("bronze_path")
load_date = dbutils.widgets.get("load_date")

# COMMAND ----------

def with_ingestion_columns(df):
    return (
        df.withColumn("ingestion_date", lit(load_date))
        .withColumn("source_file_name", input_file_name())
        .withColumn("load_timestamp", current_timestamp())
    )

# COMMAND ----------

customers_df = (
    spark.read.option("header", "true")
    .csv(f"{source_path}/customers.csv")
    .select(
        col("customer_id").cast("string"),
        col("customer_name").cast("string"),
        col("email_domain").cast("string"),
        col("city").cast("string"),
        col("state").cast("string"),
        to_date(col("signup_date")).alias("signup_date"),
    )
)

orders_df = (
    spark.read.option("multiLine", "true")
    .json(f"{source_path}/orders.json")
    .select(
        col("order_id").cast("string"),
        col("customer_id").cast("string"),
        to_date(col("order_date")).alias("order_date"),
        col("order_status").cast("string"),
        col("order_channel").cast("string"),
    )
)

order_items_df = (
    spark.read.option("header", "true")
    .csv(f"{source_path}/order_items.csv")
    .select(
        col("order_item_id").cast("string"),
        col("order_id").cast("string"),
        col("product_id").cast("string"),
        col("quantity").cast("int"),
        col("unit_price").cast("decimal(10,2)"),
    )
)

products_df = (
    spark.read.option("header", "true")
    .csv(f"{source_path}/products.csv")
    .select(
        col("product_id").cast("string"),
        col("product_name").cast("string"),
        col("category").cast("string"),
        col("list_price").cast("decimal(10,2)"),
        col("active_flag").cast("string"),
    )
)

# COMMAND ----------

with_ingestion_columns(customers_df).write.format("delta").mode("overwrite").save(f"{bronze_path}/bronze_customers")
with_ingestion_columns(orders_df).write.format("delta").mode("overwrite").save(f"{bronze_path}/bronze_orders")
with_ingestion_columns(order_items_df).write.format("delta").mode("overwrite").save(f"{bronze_path}/bronze_order_items")
with_ingestion_columns(products_df).write.format("delta").mode("overwrite").save(f"{bronze_path}/bronze_products")

# COMMAND ----------

spark.sql(f"CREATE TABLE IF NOT EXISTS bronze_customers USING DELTA LOCATION '{bronze_path}/bronze_customers'")
spark.sql(f"CREATE TABLE IF NOT EXISTS bronze_orders USING DELTA LOCATION '{bronze_path}/bronze_orders'")
spark.sql(f"CREATE TABLE IF NOT EXISTS bronze_order_items USING DELTA LOCATION '{bronze_path}/bronze_order_items'")
spark.sql(f"CREATE TABLE IF NOT EXISTS bronze_products USING DELTA LOCATION '{bronze_path}/bronze_products'")
