# Databricks Setup

## Cluster Setup
Create a small learning cluster in Azure Databricks with a runtime that supports Delta Lake. Use a personal lab workspace and avoid storing secrets in notebooks.

## Upload Sample Data
Generate files locally:

```bash
python scripts/generate_sample_data.py
```

Upload the files to DBFS, for example:

```text
/FileStore/data_engineering_portfolio/ecommerce/raw/
```

You can also use an ADLS path such as:

```text
abfss://<container-name>@<storage-account-name>.dfs.core.windows.net/ecommerce/raw/
```

## Import Notebooks
Import files from the `notebooks/` folder into a Databricks workspace folder.

## Run Order
1. `01_ingest_bronze.py`
2. `02_transform_silver.py`
3. `03_create_gold_tables.py`
4. `04_scd_type_1_product_updates.py`
5. `05_scd_type_2_customer_history.py`
6. `06_delta_history_restore_demo.py`
