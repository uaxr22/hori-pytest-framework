# Function Summary Guide

This document gives a short explanation of what every important function does.

## `src/utils/env_loader.py`
- `load_environment()` loads `.env` values once.
- `require_env(name, default=None)` returns an environment variable and raises an error if a required one is missing.
- `optional_int_env(name, default=None)` safely reads integer environment variables.

## `src/utils/logging_utils.py`
- `get_logger(name)` returns a configured Python logger.

## `src/utils/sql_safety.py`
- `validate_identifier(name)` allows only safe SQL identifiers such as table or column names.
- `csv_identifier_list(names)` turns a list of safe identifiers into a comma-separated SQL fragment.

## `src/db/oracle_client.py`
- `get_oracle_connection()` opens and closes Oracle connections safely.
- `run_query(sql)` runs a SQL statement and returns rows as dictionaries.

## `src/db/redshift_client.py`
- `get_redshift_connection()` opens and closes Redshift connections safely.
- `run_query(sql)` runs a SQL statement and returns rows as dictionaries.

## `src/compare/models.py`
- `ComparisonReport` stores evidence such as mismatches and output folder.
- `ComparisonResult` stores pass/fail plus the report.

## `config/horizon/target_naming.py`
- `redshift_base_table_for_schema_compare(table_upper)` builds the expected Redshift base table name.
- `redshift_view_for_data_compare(table_upper)` builds the expected Redshift query object name.

## `config/horizon/datatype_mappings.py`
- `map_oracle_to_redshift_family(oracle_type)` converts Oracle datatypes into broad comparable families.
- `map_redshift_to_family(redshift_type)` converts Redshift datatypes into broad comparable families.

## `config/horizon/table_configs.py`
- `get_table_config(table_name)` returns the table configuration used by the framework.
- `list_supported_tables()` returns all configured tables.

## `src/compare/table_config_resolver.py`
- `resolve_table_runtime_config(table_name)` merges config values with naming defaults and returns a runtime-ready dictionary.

## `src/reporting/csv_exporter.py`
- `ensure_report_folder(folder)` creates a report folder if it does not exist.
- `write_rows_to_csv(file_path, rows)` writes evidence rows to CSV.

## `src/compare/schema_compare.py`
- `fetch_oracle_columns(table_name)` gets Oracle metadata for a table.
- `fetch_redshift_columns(table_name)` gets Redshift metadata for a table.
- `compare_schema(table_name)` compares source and target structure and returns a result object.

## `src/compare/record_count_compare.py`
- `fetch_oracle_count(table_name)` gets Oracle row count.
- `fetch_redshift_count(table_name)` gets Redshift row count.
- `compare_record_count(table_name)` compares row counts and returns a result object.

## `src/compare/duplicate_check.py`
- `fetch_duplicate_groups(target_object, key_columns)` finds duplicate keys in Redshift.
- `check_target_duplicates(table_name)` runs the duplicate check and returns a result object.

## `src/compare/data_compare.py`
- `build_ordered_select_sql(table_name, columns, keys, row_limit)` builds deterministic sample SQL.
- `index_rows_by_key(rows, key_columns)` aligns rows using business keys.
- `compare_data(table_name, row_limit=None)` compares source and target sample data.

## `tests/conftest.py`
- `pytest_addoption(parser)` adds the `--table` and `--row-limit` runtime options.
- `prepare_runtime()` loads env values and creates report folders.
- `table_name(pytestconfig)` returns the selected table.
- `row_limit(pytestconfig)` returns the selected row limit.

## `tests/etl/horizon/*.py`
Each test module is intentionally small. It calls one engine function and fails with a clear message if a mismatch exists.
