"""Shared helpers for loading and validating environment variables.

This module keeps environment handling in one place so the rest of the code
can stay cleaner and easier to test.
"""

from __future__ import annotations

import os
from typing import Optional

from dotenv import find_dotenv, load_dotenv


_ENV_LOADED = False


def load_environment() -> None:
    """Load values from a local .env file once.

    Why this exists:
    - avoids repeating `load_dotenv()` in many files
    - keeps runtime setup consistent
    - makes tests more predictable
    """
    global _ENV_LOADED
    if not _ENV_LOADED:
        load_dotenv(find_dotenv(usecwd=True), override=False)
        _ENV_LOADED = True


def require_env(name: str, default: Optional[str] = None) -> str:
    """Return a required environment variable or raise a clear error.

    Args:
        name: The environment variable name to look up.
        default: Optional fallback value.

    Returns:
        The resolved environment variable as a string.

    Raises:
        RuntimeError: If the variable is missing or blank.
    """
    load_environment()
    value = os.getenv(name, default)
    if value is None or str(value).strip() == "":
        raise RuntimeError(f"Missing required environment variable: {name}")
    return str(value)


def optional_int_env(name: str, default: Optional[int] = None) -> Optional[int]:
    """Safely read an optional integer environment variable.

    Returns None if the variable is missing and no default is supplied.
    Raises a clear error if the value exists but is not an integer.
    """
    load_environment()
    raw_value = os.getenv(name)
    if raw_value is None or raw_value == "":
        return default

    try:
        return int(raw_value)
    except ValueError as exc:
        raise RuntimeError(f"Environment variable {name} must be an integer") from exc
