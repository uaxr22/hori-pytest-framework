# Run Guide

## Run one table end to end

```bash
python -m pytest tests/etl/horizon -q --table=HEADLEAS
```

## Run schema only

```bash
python -m pytest tests/etl/horizon/test_schema_structure_source_to_target.py -q --table=HEADLEAS
```

## Run record count only

```bash
python -m pytest tests/etl/horizon/test_record_count_source_to_target.py -q --table=HEADLEAS
```

## Run duplicate check only

```bash
python -m pytest tests/etl/horizon/test_duplicate_check_target.py -q --table=HEADLEAS
```

## Run data compare with a row limit

```bash
python -m pytest tests/etl/horizon/test_data_compare_source_to_target.py -q --table=HEADLEAS --row-limit=100
```

## What to configure for a new table

1. add a new entry in `config/horizon/table_configs.py`
2. set the primary keys
3. set the expected target view if it differs from the default
4. set any columns to ignore
5. run schema compare first
6. then run count, duplicate, and data checks
