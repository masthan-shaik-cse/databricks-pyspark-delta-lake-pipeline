# Data Dictionary

## customers.csv
| Column | Description |
| --- | --- |
| customer_id | Synthetic customer key |
| customer_name | Customer full name |
| email_domain | Safe domain-only email field |
| city | Customer city |
| state | Customer state |
| signup_date | Signup date |

## orders.json
| Column | Description |
| --- | --- |
| order_id | Order key |
| customer_id | Customer key |
| order_date | Order date |
| order_status | Created, Delivered, Cancelled, or Returned |
| order_channel | Web, Mobile, or Store |

## order_items.csv
| Column | Description |
| --- | --- |
| order_item_id | Order line key |
| order_id | Parent order key |
| product_id | Product key |
| quantity | Quantity ordered |
| unit_price | Unit price |

## products.csv
| Column | Description |
| --- | --- |
| product_id | Product key |
| product_name | Product name |
| category | Product category |
| list_price | Current list price |
| active_flag | Whether product is active |

## Gold Tables
- `gold_daily_sales`: sales amount by order date.
- `gold_customer_lifetime_value`: total spend by customer.
- `gold_product_performance`: product quantity and revenue summary.
