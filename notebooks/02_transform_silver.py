# Databricks notebook source

# COMMAND ----------

from pyspark.sql import Window
from pyspark.sql.functions import (
    col,
    concat_ws,
    count,
    current_timestamp,
    date_format,
    initcap,
    lit,
    lower,
    row_number,
    sum as spark_sum,
    to_date,
    trim,
    udf,
    when,
)
from pyspark.sql.types import StringType

dbutils.widgets.text("bronze_path", "/FileStore/data_engineering_portfolio/ecommerce/bronze")
dbutils.widgets.text("silver_path", "/FileStore/data_engineering_portfolio/ecommerce/silver")

bronze_path = dbutils.widgets.get("bronze_path")
silver_path = dbutils.widgets.get("silver_path")

# COMMAND ----------

def loyalty_band(total_orders):
    if total_orders is None:
        return "New"
    if total_orders >= 5:
        return "High"
    if total_orders >= 2:
        return "Medium"
    return "New"


loyalty_band_udf = udf(loyalty_band, StringType())

# COMMAND ----------

customers = spark.read.format("delta").load(f"{bronze_path}/bronze_customers")
orders = spark.read.format("delta").load(f"{bronze_path}/bronze_orders")
order_items = spark.read.format("delta").load(f"{bronze_path}/bronze_order_items")
products = spark.read.format("delta").load(f"{bronze_path}/bronze_products")

# COMMAND ----------

customer_window = Window.partitionBy("customer_id").orderBy(col("load_timestamp").desc())
customers_clean = (
    customers.select(
        trim(col("customer_id")).alias("customer_id"),
        initcap(trim(col("customer_name"))).alias("customer_name"),
        lower(trim(col("email_domain"))).alias("email_domain"),
        initcap(trim(col("city"))).alias("city"),
        initcap(trim(col("state"))).alias("state"),
        to_date(col("signup_date")).alias("signup_date"),
        col("load_timestamp"),
    )
    .filter(col("customer_id").isNotNull())
    .withColumn("row_num", row_number().over(customer_window))
    .filter(col("row_num") == 1)
    .drop("row_num")
    .withColumn("customer_location", concat_ws(", ", col("city"), col("state")))
)

orders_clean = (
    orders.select(
        trim(col("order_id")).alias("order_id"),
        trim(col("customer_id")).alias("customer_id"),
        to_date(col("order_date")).alias("order_date"),
        initcap(trim(col("order_status"))).alias("order_status"),
        initcap(trim(col("order_channel"))).alias("order_channel"),
    )
    .filter(col("order_id").isNotNull())
    .filter(col("customer_id").isNotNull())
    .withColumn("order_month", date_format(col("order_date"), "yyyy-MM"))
    .withColumn("is_completed_order", when(col("order_status") == "Delivered", lit(1)).otherwise(lit(0)))
    .sort("order_date", "order_id")
    .dropDuplicates(["order_id"])
)

order_items_clean = (
    order_items.select(
        trim(col("order_item_id")).alias("order_item_id"),
        trim(col("order_id")).alias("order_id"),
        trim(col("product_id")).alias("product_id"),
        col("quantity").cast("int"),
        col("unit_price").cast("decimal(10,2)"),
    )
    .filter(col("order_item_id").isNotNull())
    .filter(col("quantity") > 0)
    .withColumn("line_amount", col("quantity") * col("unit_price"))
    .dropDuplicates(["order_item_id"])
)

products_clean = (
    products.select(
        trim(col("product_id")).alias("product_id"),
        initcap(trim(col("product_name"))).alias("product_name"),
        initcap(trim(col("category"))).alias("category"),
        col("list_price").cast("decimal(10,2)"),
        col("active_flag"),
    )
    .filter(col("product_id").isNotNull())
    .dropDuplicates(["product_id"])
)

# COMMAND ----------

customer_order_counts = orders_clean.groupBy("customer_id").agg(count("*").alias("total_orders"))
customers_enriched = (
    customers_clean.join(customer_order_counts, "customer_id", "left")
    .withColumn("loyalty_band", loyalty_band_udf(col("total_orders")))
    .withColumn("silver_load_timestamp", current_timestamp())
)

completed_orders = orders_clean.filter(col("is_completed_order") == 1)
cancelled_orders = orders_clean.filter(col("order_status") == "Cancelled")
order_status_union = completed_orders.unionByName(cancelled_orders)

orders_enriched = (
    orders_clean.join(customers_clean.select("customer_id", "customer_location"), "customer_id", "left")
    .withColumn("silver_load_timestamp", current_timestamp())
)

item_product_enriched = (
    order_items_clean.join(products_clean, "product_id", "left")
    .withColumn("silver_load_timestamp", current_timestamp())
)

product_revenue_summary = (
    item_product_enriched.groupBy("product_id", "product_name", "category")
    .agg(spark_sum("line_amount").alias("total_line_amount"))
)

# COMMAND ----------

customers_enriched.write.format("delta").mode("overwrite").save(f"{silver_path}/silver_customers")
orders_enriched.write.format("delta").mode("overwrite").save(f"{silver_path}/silver_orders")
item_product_enriched.write.format("delta").mode("overwrite").save(f"{silver_path}/silver_order_items")
products_clean.write.format("delta").mode("overwrite").save(f"{silver_path}/silver_products")
product_revenue_summary.write.format("delta").mode("overwrite").save(f"{silver_path}/silver_product_revenue_summary")
order_status_union.write.format("delta").mode("overwrite").save(f"{silver_path}/silver_order_status_review")

# COMMAND ----------

for table_name in ["silver_customers", "silver_orders", "silver_order_items", "silver_products"]:
    df = spark.read.format("delta").load(f"{silver_path}/{table_name}")
    print(table_name, "row_count", df.count())

print("Null customer IDs:", customers_enriched.filter(col("customer_id").isNull()).count())
print("Duplicate order IDs:", orders_enriched.groupBy("order_id").count().filter(col("count") > 1).count())
