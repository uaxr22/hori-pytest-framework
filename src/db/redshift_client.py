"""Amazon Redshift database helper functions."""

from __future__ import annotations

from contextlib import contextmanager
from typing import Any

import psycopg2

from src.utils.env_loader import optional_int_env, require_env
from src.utils.logging_utils import get_logger


logger = get_logger(__name__)


@contextmanager
def get_redshift_connection():
    """Open a Redshift connection and close it safely."""
    host = require_env("REDSHIFT_HOST")
    port = optional_int_env("REDSHIFT_PORT", 5439)
    dbname = require_env("REDSHIFT_DB")
    user = require_env("REDSHIFT_USER")
    password = require_env("REDSHIFT_PASSWORD")

    logger.info("Opening Redshift connection to %s:%s/%s", host, port, dbname)
    connection = psycopg2.connect(
        host=host,
        port=port,
        dbname=dbname,
        user=user,
        password=password,
        sslmode="require",
        connect_timeout=10,
    )

    try:
        yield connection
    finally:
        connection.close()
        logger.info("Redshift connection closed")


def run_query(sql: str) -> list[dict[str, Any]]:
    """Run a SQL query against Redshift and return rows as dictionaries."""
    logger.info("Running Redshift query")
    with get_redshift_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(sql)
            column_names = [desc[0].lower() for desc in cursor.description]
            rows = cursor.fetchall()

    return [dict(zip(column_names, row)) for row in rows]
