"""Central naming rules for Redshift target objects."""

from __future__ import annotations


def redshift_base_table_for_schema_compare(table_upper: str) -> str:
    """Return the expected Redshift base table name for schema checks."""
    table = table_upper.strip().lower()
    return f"ioblend_{table}_base"



def redshift_view_for_data_compare(table_upper: str) -> str:
    """Return the expected Redshift object used for data and count checks."""
    return table_upper.strip().lower()
