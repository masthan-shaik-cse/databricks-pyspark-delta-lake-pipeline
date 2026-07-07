# Architecture

```text
Raw CSV and JSON files in DBFS or ADLS
            |
            v
Bronze Delta tables
  - bronze_customers
  - bronze_orders
  - bronze_order_items
  - bronze_products
            |
            v
Silver Delta tables
  - cleaned columns
  - casts and date handling
  - joins and duplicate removal
  - data quality checks
            |
            v
Gold Delta tables and Spark SQL views
  - gold_daily_sales
  - gold_customer_lifetime_value
  - gold_product_performance
            |
            v
Reporting or Azure SQL placeholder
```

The project is designed for a personal Databricks workspace. All paths use placeholders and widgets so they can be changed safely.
