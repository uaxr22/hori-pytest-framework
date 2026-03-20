"""Per-table configuration.

This is where you onboard new tables. In most cases, adding a new table should
require configuration only, not engine changes.
"""

from __future__ import annotations

from copy import deepcopy


TABLE_CONFIGS = {
    "HEADLEAS": {
        "primary_keys": ["LEASECODE"],
        "ignore_columns": ["LOAD_TS", "INGEST_TS", "AUDIT_TS"],
        "target_view": "headleas",
        "source_schema": "HORIZON",
        "target_schema": "public",
        "sample_order_by": ["LEASECODE"],
    },
    "GROUPS": {
        "primary_keys": ["GROUPCODE"],
        "ignore_columns": ["LOAD_TS", "INGEST_TS", "AUDIT_TS"],
        "target_view": "groups",
        "source_schema": "HORIZON",
        "target_schema": "public",
        "sample_order_by": ["GROUPCODE"],
    },
}


DEFAULT_CONFIG = {
    "primary_keys": [],
    "ignore_columns": ["LOAD_TS", "INGEST_TS", "AUDIT_TS"],
    "source_schema": "HORIZON",
    "target_schema": "public",
    "sample_order_by": [],
}


def get_table_config(table_name: str) -> dict:
    """Return a merged configuration dictionary for one table."""
    table_upper = table_name.strip().upper()
    merged = deepcopy(DEFAULT_CONFIG)
    merged.update(deepcopy(TABLE_CONFIGS.get(table_upper, {})))
    return merged



def list_supported_tables() -> list[str]:
    """Return supported table names in sorted order."""
    return sorted(TABLE_CONFIGS.keys())
