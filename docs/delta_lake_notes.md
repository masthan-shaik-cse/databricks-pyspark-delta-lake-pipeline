# Delta Lake Notes

Delta Lake stores data files with a transaction log. This helps Spark track reliable table versions and supports safer updates than plain files.

## ACID Concept
ACID means atomicity, consistency, isolation, and durability. In simple words, table changes should complete correctly or not be applied halfway.

## DML
Delta supports SQL-style operations such as `INSERT`, `UPDATE`, `DELETE`, and `MERGE`.

## History and Restore
`DESCRIBE HISTORY` shows table versions. Restore lets you return a table to an earlier version in a learning environment.

## SCD Type 1
SCD Type 1 overwrites old dimension values with the latest values. It is useful when history is not required.

## SCD Type 2
SCD Type 2 keeps history by adding effective dates and an `is_current` flag. It is useful when changes such as address history matter.
