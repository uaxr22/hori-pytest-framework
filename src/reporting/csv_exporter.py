"""Simple CSV evidence writer."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable



def ensure_report_folder(folder: str) -> str:
    """Create a report folder if it does not exist and return its path."""
    path = Path(folder)
    path.mkdir(parents=True, exist_ok=True)
    return str(path)



def write_rows_to_csv(file_path: str, rows: Iterable[dict]) -> None:
    """Write dictionaries to CSV.

    If there are no rows, an empty file with no header is created.
    """
    rows = list(rows)
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as handle:
        if not rows:
            handle.write("")
            return

        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
