-- Spark SQL reporting views over Gold Delta tables.
CREATE OR REPLACE VIEW vw_daily_sales_summary AS
SELECT
    order_date,
    order_count,
    total_quantity,
    sales_amount
FROM gold_daily_sales;

CREATE OR REPLACE VIEW vw_customer_lifetime_value AS
SELECT
    customer_id,
    customer_name,
    customer_location,
    completed_orders,
    lifetime_value
FROM gold_customer_lifetime_value;

CREATE OR REPLACE VIEW vw_product_performance AS
SELECT
    product_id,
    product_name,
    category,
    total_units_sold,
    product_revenue
FROM gold_product_performance;
