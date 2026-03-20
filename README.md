# Rebuilt Horizon Pytest Framework

This is a clean, production-oriented rebuild of the original Horizon ETL automation framework.

It is designed to validate Oracle source tables against Amazon Redshift target objects using a reusable, configuration-driven approach.

## What this framework does

- validates schema structure
- compares source and target record counts
- checks for duplicate keys in the target
- compares sampled data values using configured business keys
- exports simple CSV evidence for failures
- generates a pytest HTML report

## Why this rebuild exists

The original repository had a good design direction, but it needed a cleaner structure, stronger environment validation, safer database handling, more consistent naming, and easier-to-read commented code.

This rebuild keeps the same purpose but recreates the code in a simpler and safer way for production-style use.

## High-level structure

- `config/` holds table metadata and naming rules
- `src/db/` contains database connection helpers
- `src/compare/` contains comparison logic
- `src/reporting/` writes evidence files
- `src/utils/` contains shared utilities
- `tests/` contains pytest entry-point tests only
- `docs/` contains function summaries and run notes

## Main test types

### 1. Schema compare
Checks that Oracle and Redshift columns match on:
- column name
- column order
- mapped datatype
- nullable flag where possible

### 2. Record count compare
Checks that Oracle and Redshift row counts match for the selected table.

### 3. Duplicate check
Checks the target for duplicate business keys using configured primary keys.

### 4. Data compare
Pulls a limited ordered sample from source and target, aligns rows by configured keys, and compares values column by column.

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Create your environment file

Copy `.env.example` to `.env` and populate your real values.

### 3. Run tests

Run all Horizon tests for one table:

```bash
python -m pytest tests/etl/horizon -q --table=HEADLEAS
```

Run just schema comparison:

```bash
python -m pytest tests/etl/horizon/test_schema_structure_source_to_target.py -q --table=HEADLEAS
```

Run data comparison with a row limit:

```bash
python -m pytest tests/etl/horizon/test_data_compare_source_to_target.py -q --table=HEADLEAS --row-limit=100
```

## Notes

- This rebuild is production-oriented, but you still need valid database access and correct table configuration for your environment.
- The data comparison logic is intentionally conservative and simple, so it is easier to understand, support, and extend.
- The framework is designed so that onboarding a new table mostly requires configuration changes rather than engine rewrites.

## Recommended next enhancements

- add CI pipeline YAML for GitHub Actions or Azure DevOps
- add retry decorators for transient DB failures
- add richer HTML evidence dashboards
- add partition or date filtering support for very large tables
- add Great Expectations only if your team truly needs it
