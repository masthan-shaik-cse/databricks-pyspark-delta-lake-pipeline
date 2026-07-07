# Runbook

## Normal Run
1. Confirm source files exist in DBFS or ADLS.
2. Set notebook widgets for environment and paths.
3. Run Bronze ingestion.
4. Run Silver transformations and review quality checks.
5. Run Gold table creation and validation queries.
6. Run SCD and Delta history notebooks for learning demos.

## Re-run Process
For a full refresh in a learning workspace, rerun notebooks in numeric order with `overwrite` mode. For incremental practice, change the load date widget and update source paths.

## Troubleshooting
- Path error: check DBFS or ADLS folder spelling.
- Header issue: confirm CSV files have headers.
- Delta table not found: run the previous notebook first.
- Merge issue: confirm product or customer keys are unique in the update file.
