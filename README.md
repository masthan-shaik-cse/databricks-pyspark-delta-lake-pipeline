# Databricks PySpark Transformation and Delta Lake Pipeline

## 1. Business Problem
E-commerce teams need clean and trusted sales tables from raw customer, order, item, and product files. A fresher data engineer should understand how raw data is organized into Bronze, Silver, and Gold layers before it is used for analysis.

This is a learning portfolio implementation and does not claim real production deployment.

## 2. Project Objective
Build a Databricks project that reads raw files, transforms them using PySpark and Spark SQL, and creates Delta Lake Bronze, Silver, and Gold layers. The project also demonstrates SCD Type 1, SCD Type 2, Delta history, and restore concepts.

## 3. Tech Stack
- Azure Databricks
- PySpark
- Spark SQL
- Delta Lake
- DBFS and ADLS placeholder paths
- dbutils widgets
- Azure SQL placeholder
- Python standard library
- SQL
- GitHub and VS Code

## 4. Architecture
Raw CSV and JSON files are uploaded to DBFS or ADLS. Databricks notebooks ingest them into Bronze Delta tables, clean and join them into Silver tables, and aggregate them into Gold tables for reporting.

See `docs/architecture.md` for the full flow.

### End-to-End System Architecture
![Databricks Medallion Architecture Flow](docs/architecture_diagrams/databricks-medallion-flow.png)

---

### Gold Layer Star Schema
![Databricks Gold Star Schema](docs/architecture_diagrams/databricks-gold-star-schema.png)

## 5. Folder Structure
```text
notebooks/                   Databricks notebook source files
data/sample/                 Synthetic input files
data/expected_output/        Expected table notes
docs/                        Setup, runbook, data dictionary, and Delta notes
scripts/                     Python standard library sample data generator
sql/                         Spark SQL view and Delta examples
```

## 6. Dataset
The synthetic e-commerce dataset includes customers, orders, order items, products, product updates, and customer address changes. It is small enough for interviews and local review.

### Analytics Dashboards & Artifacts
This section contains dashboard-style outputs generated from the synthetic e-commerce data after the Bronze, Silver, and Gold layer design. These visuals follow a professional BI-style layout with filters, KPI cards, validation panels, and project-specific charts.

---

#### Medallion Pipeline Execution Dashboard
Shows the Bronze, Silver, and Gold pipeline structure, raw dataset counts, and notebook execution flow.

![E-commerce medallion flow dashboard](docs/output_images/ecommerce-medallion-flow-dashboard.png)

---

#### Gold Daily Sales Trend Dashboard
Shows daily sales movement from delivered orders. This is the type of trend output that can be produced from the Gold layer for business reporting.

![Gold daily sales trend](docs/output_images/ecommerce-daily-sales-gold.png)

---

#### Gold Product Revenue Performance Dashboard
Ranks products by revenue after joining order items with product details. This output demonstrates how Silver joins can support Gold-level product analytics.

![Gold product revenue performance](docs/output_images/ecommerce-product-revenue-gold.png)

---

#### Gold Customer Lifetime Value Dashboard
Shows customer-level lifetime value based on completed sales. This demonstrates how the Gold layer can prepare customer analytics for downstream reporting.

![Gold customer lifetime value](docs/output_images/ecommerce-customer-ltv-gold.png)

---

#### SCD Change Tracking Dashboard
Explains the SCD Type 1 product overwrite pattern and SCD Type 2 customer history pattern using the provided update files.

![E-commerce SCD change tracking dashboard](docs/output_images/ecommerce-scd-change-tracking.png)

---

#### Delta Quality and History Dashboard
Summarizes quality checks, Delta SQL operations, and operational runbook areas for the Databricks pipeline.

![E-commerce Delta quality dashboard](docs/output_images/ecommerce-delta-quality-dashboard.png)

## 7. Processing Flow
1. Generate sample data.
2. Upload sample files to DBFS or ADLS.
3. Run notebooks in numeric order.
4. Create Bronze Delta tables from raw files.
5. Transform Bronze data into clean Silver tables.
6. Create Gold reporting tables and views.
7. Review Delta history and SCD examples.

## 8. How to Run
Generate local sample files:

```bash
python scripts/generate_sample_data.py
```

In Databricks, upload the generated files to a path such as `/FileStore/data_engineering_portfolio/ecommerce/raw/` or an ADLS placeholder path. Import notebooks from `notebooks/` and run them in numeric order.

## 9. Data Quality Checks
- Row count checks between Bronze and Silver.
- Null checks for required IDs.
- Duplicate checks for customer, order, item, and product keys.
- Validation queries for Gold outputs.

## 10. Monitoring and Troubleshooting
Use Databricks notebook run output, table row counts, Delta history, and Spark SQL validation queries to troubleshoot failures. Common issues are wrong file paths, missing headers, incorrect date formats, or uncreated Delta table paths.

## 11. Key Learnings
- How to structure a Bronze, Silver, and Gold lakehouse workflow.
- How PySpark transformations support data cleaning.
- How Spark SQL views support reporting.
- How Delta Lake supports DML, history, restore, and SCD patterns.

## 12. Future Improvements
- Add more realistic late-arriving data scenarios.
- Add incremental load parameters.
- Add more business validations for returns and cancelled orders.
- Connect Gold views to Power BI basics.
