-- Delta Lake SQL examples for learning.
CREATE TABLE IF NOT EXISTS demo_delta_products (
    product_id STRING,
    product_name STRING,
    category STRING,
    list_price DECIMAL(10,2)
)
USING DELTA;

INSERT INTO demo_delta_products VALUES ('P100', 'Demo Product', 'Demo', 100.00);

UPDATE demo_delta_products
SET list_price = 110.00
WHERE product_id = 'P100';

DELETE FROM demo_delta_products
WHERE product_id = 'P999';

MERGE INTO demo_delta_products AS target
USING (SELECT 'P100' AS product_id, 'Demo Product Updated' AS product_name, 'Demo' AS category, 120.00 AS list_price) AS source
ON target.product_id = source.product_id
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;

DESCRIBE HISTORY demo_delta_products;

-- Restore concept for a lab table:
-- RESTORE TABLE demo_delta_products TO VERSION AS OF 0;
