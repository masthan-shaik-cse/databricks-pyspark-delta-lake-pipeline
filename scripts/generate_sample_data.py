"""Generate small synthetic e-commerce files using Python standard library only."""

import csv
import json
from pathlib import Path


OUTPUT_DIR = Path(__file__).resolve().parents[1] / "data" / "sample"


def write_csv(file_name, rows):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIR / file_name).open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_json(file_name, rows):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with (OUTPUT_DIR / file_name).open("w", encoding="utf-8") as json_file:
        json.dump(rows, json_file, indent=2)
        json_file.write("\n")


def main():
    customers = [
        {"customer_id": "C001", "customer_name": "Aarav Reddy", "email_domain": "example.com", "city": "Hyderabad", "state": "Telangana", "signup_date": "2025-01-05"},
        {"customer_id": "C002", "customer_name": "Diya Sharma", "email_domain": "example.com", "city": "Bengaluru", "state": "Karnataka", "signup_date": "2025-01-10"},
        {"customer_id": "C003", "customer_name": "Vihaan Patel", "email_domain": "example.com", "city": "Pune", "state": "Maharashtra", "signup_date": "2025-01-15"},
        {"customer_id": "C004", "customer_name": "Meera Iyer", "email_domain": "example.com", "city": "Chennai", "state": "Tamil Nadu", "signup_date": "2025-02-01"},
        {"customer_id": "C005", "customer_name": "Sara Ali", "email_domain": "example.com", "city": "Delhi", "state": "Delhi", "signup_date": "2025-02-11"},
        {"customer_id": "C006", "customer_name": "Kabir Khan", "email_domain": "example.com", "city": "Mumbai", "state": "Maharashtra", "signup_date": "2025-02-19"},
        {"customer_id": "C007", "customer_name": "Nisha Gupta", "email_domain": "example.com", "city": "Jaipur", "state": "Rajasthan", "signup_date": "2025-03-02"},
        {"customer_id": "C008", "customer_name": "Rohan Das", "email_domain": "example.com", "city": "Kolkata", "state": "West Bengal", "signup_date": "2025-03-12"},
    ]
    products = [
        {"product_id": "P001", "product_name": "Wireless Mouse", "category": "Accessories", "list_price": "799.00", "active_flag": "Y"},
        {"product_id": "P002", "product_name": "USB Keyboard", "category": "Accessories", "list_price": "1199.00", "active_flag": "Y"},
        {"product_id": "P003", "product_name": "Laptop Stand", "category": "Office", "list_price": "1499.00", "active_flag": "Y"},
        {"product_id": "P004", "product_name": "Bluetooth Speaker", "category": "Audio", "list_price": "2499.00", "active_flag": "Y"},
        {"product_id": "P005", "product_name": "HD Webcam", "category": "Office", "list_price": "3299.00", "active_flag": "Y"},
        {"product_id": "P006", "product_name": "Travel Adapter", "category": "Travel", "list_price": "699.00", "active_flag": "Y"},
    ]
    orders = [
        {"order_id": f"O{i:03d}", "customer_id": f"C{((i - 1) % 8) + 1:03d}", "order_date": f"2025-04-{i:02d}", "order_status": ["Delivered", "Delivered", "Created", "Cancelled"][i % 4], "order_channel": ["Web", "Mobile", "Store"][i % 3]}
        for i in range(1, 13)
    ]
    order_items = []
    item_id = 1
    for order_index in range(1, 13):
        for line in range(1, 3):
            product_id = f"P{((order_index + line - 2) % 6) + 1:03d}"
            price = products[int(product_id[1:]) - 1]["list_price"]
            order_items.append(
                {
                    "order_item_id": f"OI{item_id:04d}",
                    "order_id": f"O{order_index:03d}",
                    "product_id": product_id,
                    "quantity": str((order_index + line) % 3 + 1),
                    "unit_price": price,
                }
            )
            item_id += 1
    product_updates = [
        {"product_id": "P002", "product_name": "USB Keyboard Pro", "category": "Accessories", "list_price": "1399.00", "active_flag": "Y", "update_date": "2025-05-01"},
        {"product_id": "P006", "product_name": "Travel Adapter", "category": "Travel", "list_price": "749.00", "active_flag": "Y", "update_date": "2025-05-01"},
    ]
    customer_address_changes = [
        {"customer_id": "C003", "city": "Mumbai", "state": "Maharashtra", "change_date": "2025-05-05"},
        {"customer_id": "C005", "city": "Noida", "state": "Uttar Pradesh", "change_date": "2025-05-10"},
    ]

    write_csv("customers.csv", customers)
    write_json("orders.json", orders)
    write_csv("order_items.csv", order_items)
    write_csv("products.csv", products)
    write_csv("product_updates.csv", product_updates)
    write_csv("customer_address_changes.csv", customer_address_changes)
    print(f"Generated e-commerce sample data in {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
