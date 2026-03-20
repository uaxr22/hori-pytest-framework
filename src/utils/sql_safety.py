"""Helpers that reduce SQL injection risk for dynamic identifiers.

Important note:
User values such as table names or column names cannot be parameterized by most
DB drivers the same way data values can. Because of that, we validate them very
strictly before putting them into SQL text.
"""

from __future__ import annotations

import re
from typing import Iterable


_IDENTIFIER_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")


def validate_identifier(name: str) -> str:
    """Validate and return a safe SQL identifier.

    Only letters, numbers, and underscores are allowed, and the identifier must
    start with a letter.
    """
    cleaned = name.strip()
    if not _IDENTIFIER_PATTERN.fullmatch(cleaned):
        raise ValueError(f"Unsafe SQL identifier: {name}")
    return cleaned


def csv_identifier_list(names: Iterable[str]) -> str:
    """Convert a list of identifiers to a safe comma-separated SQL fragment."""
    return ", ".join(validate_identifier(name) for name in names)
