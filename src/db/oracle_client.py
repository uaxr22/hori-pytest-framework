"""Oracle database helper functions.

The code in this file is intentionally small and readable so beginners can
follow the connection flow.
"""

from __future__ import annotations

from contextlib import contextmanager
from typing import Any

import oracledb

from src.utils.env_loader import optional_int_env, require_env
from src.utils.logging_utils import get_logger


logger = get_logger(__name__)


@contextmanager
def get_oracle_connection():
    """Open an Oracle connection and close it safely.

    This function is a context manager so callers can use:

        with get_oracle_connection() as conn:
            ...
    """
    host = require_env("ORACLE_HOST")
    port = optional_int_env("ORACLE_PORT", 1521)
    service_name = require_env("ORACLE_SERVICE_NAME")
    user = require_env("ORACLE_USER")
    password = require_env("ORACLE_PASSWORD")

    dsn = oracledb.makedsn(host=host, port=port, service_name=service_name)
    logger.info("Opening Oracle connection to %s:%s/%s", host, port, service_name)
    connection = oracledb.connect(user=user, password=password, dsn=dsn)

    try:
        yield connection
    finally:
        connection.close()
        logger.info("Oracle connection closed")


def run_query(sql: str) -> list[dict[str, Any]]:
    """Run a SQL query against Oracle and return rows as dictionaries.

    The keys come from the cursor column names.
    """
    logger.info("Running Oracle query")
    with get_oracle_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(sql)
            column_names = [desc[0].lower() for desc in cursor.description]
            rows = cursor.fetchall()

    return [dict(zip(column_names, row)) for row in rows]
