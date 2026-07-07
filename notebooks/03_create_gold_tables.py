# Databricks notebook source

# COMMAND ----------

from pyspark.sql.functions import col, countDistinct, round as spark_round, sum as spark_sum

dbutils.widgets.text("silver_path", "/FileStore/data_engineering_portfolio/ecommerce/silver")
dbutils.widgets.text("gold_path", "/FileStore/data_engineering_portfolio/ecommerce/gold")

silver_path = dbutils.widgets.get("silver_path")
gold_path = dbutils.widgets.get("gold_path")

# COMMAND ----------

silver_orders = spark.read.format("delta").load(f"{silver_path}/silver_orders")
silver_items = spark.read.format("delta").load(f"{silver_path}/silver_order_items")
silver_customers = spark.read.format("delta").load(f"{silver_path}/silver_customers")

sales_detail = (
    silver_orders.join(silver_items, "order_id", "inner")
    .filter(col("order_status") == "Delivered")
)

gold_daily_sales = (
    sales_detail.groupBy("order_date")
    .agg(
        countDistinct("order_id").alias("order_count"),
        spark_sum("quantity").alias("total_quantity"),
        spark_round(spark_sum("line_amount"), 2).alias("sales_amount"),
    )
)

gold_customer_lifetime_value = (
    sales_detail.groupBy("customer_id")
    .agg(
        countDistinct("order_id").alias("completed_orders"),
        spark_round(spark_sum("line_amount"), 2).alias("lifetime_value"),
    )
    .join(silver_customers.select("customer_id", "customer_name", "customer_location"), "customer_id", "left")
)

gold_product_performance = (
    sales_detail.groupBy("product_id", "product_name", "category")
    .agg(
        spark_sum("quantity").alias("total_units_sold"),
        spark_round(spark_sum("line_amount"), 2).alias("product_revenue"),
    )
)

# COMMAND ----------

gold_daily_sales.write.format("delta").mode("overwrite").save(f"{gold_path}/gold_daily_sales")
gold_customer_lifetime_value.write.format("delta").mode("overwrite").save(f"{gold_path}/gold_customer_lifetime_value")
gold_product_performance.write.format("delta").mode("overwrite").save(f"{gold_path}/gold_product_performance")

# COMMAND ----------

spark.sql(f"CREATE TABLE IF NOT EXISTS gold_daily_sales USING DELTA LOCATION '{gold_path}/gold_daily_sales'")
spark.sql(f"CREATE TABLE IF NOT EXISTS gold_customer_lifetime_value USING DELTA LOCATION '{gold_path}/gold_customer_lifetime_value'")
spark.sql(f"CREATE TABLE IF NOT EXISTS gold_product_performance USING DELTA LOCATION '{gold_path}/gold_product_performance'")

spark.sql("SELECT * FROM gold_daily_sales ORDER BY order_date").show()
spark.sql("SELECT COUNT(*) AS gold_customer_rows FROM gold_customer_lifetime_value").show()
