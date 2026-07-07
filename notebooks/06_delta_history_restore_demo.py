# Databricks notebook source

# COMMAND ----------

dbutils.widgets.text("gold_path", "/FileStore/data_engineering_portfolio/ecommerce/gold")
gold_path = dbutils.widgets.get("gold_path")
demo_table_path = f"{gold_path}/gold_daily_sales"

# COMMAND ----------

spark.sql(f"DESCRIBE HISTORY delta.`{demo_table_path}`").show(truncate=False)

# COMMAND ----------

# Delta tables have versions. Each write creates a new table version in the transaction log.
# In a learning workspace, you can inspect versions before deciding whether to restore.
history_df = spark.sql(f"DESCRIBE HISTORY delta.`{demo_table_path}`")
history_df.select("version", "timestamp", "operation").show(truncate=False)

# COMMAND ----------

# Restore concept:
# spark.sql(f"RESTORE TABLE delta.`{demo_table_path}` TO VERSION AS OF 0")
# Keep this commented until you intentionally want to restore a lab table.
