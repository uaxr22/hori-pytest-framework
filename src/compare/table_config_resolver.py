"""Resolve table configuration into a runtime-friendly structure."""

from __future__ import annotations

from config.horizon.table_configs import get_table_config
from config.horizon.target_naming import (
    redshift_base_table_for_schema_compare,
    redshift_view_for_data_compare,
)



def resolve_table_runtime_config(table_name: str) -> dict:
    """Combine defaults, explicit config, and naming rules.

    This function gives engine modules one consistent place to read from.
    """
    table_upper = table_name.strip().upper()
    config = get_table_config(table_upper)

    return {
        "table_name": table_upper,
        "source_schema": config["source_schema"],
        "target_schema": config["target_schema"],
        "primary_keys": config["primary_keys"],
        "ignore_columns": [col.upper() for col in config["ignore_columns"]],
        "target_view": config.get("target_view") or redshift_view_for_data_compare(table_upper),
        "target_base_table": redshift_base_table_for_schema_compare(table_upper),
        "sample_order_by": config.get("sample_order_by") or config["primary_keys"],
    }
