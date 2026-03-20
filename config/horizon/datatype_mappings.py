"""Datatype-family mappings used for broad schema comparison.

Instead of comparing every engine-specific datatype exactly, we map them into
families such as string, number, date, and timestamp.
"""

from __future__ import annotations


ORACLE_TO_FAMILY = {
    "VARCHAR2": "string",
    "CHAR": "string",
    "NCHAR": "string",
    "NVARCHAR2": "string",
    "CLOB": "string",
    "NUMBER": "number",
    "FLOAT": "number",
    "BINARY_FLOAT": "number",
    "BINARY_DOUBLE": "number",
    "DATE": "date",
    "TIMESTAMP": "timestamp",
    "TIMESTAMP(6)": "timestamp",
}

REDSHIFT_TO_FAMILY = {
    "VARCHAR": "string",
    "CHARACTER VARYING": "string",
    "CHAR": "string",
    "CHARACTER": "string",
    "TEXT": "string",
    "INTEGER": "number",
    "BIGINT": "number",
    "SMALLINT": "number",
    "DECIMAL": "number",
    "NUMERIC": "number",
    "REAL": "number",
    "DOUBLE PRECISION": "number",
    "DATE": "date",
    "TIMESTAMP": "timestamp",
    "TIMESTAMP WITHOUT TIME ZONE": "timestamp",
}


def map_oracle_to_redshift_family(oracle_type: str) -> str:
    """Map an Oracle datatype to a broad comparison family."""
    return ORACLE_TO_FAMILY.get(oracle_type.upper(), "unknown")



def map_redshift_to_family(redshift_type: str) -> str:
    """Map a Redshift datatype to a broad comparison family."""
    return REDSHIFT_TO_FAMILY.get(redshift_type.upper(), "unknown")
