import pytest
from src.compare.duplicate_check import check_target_duplicates


@pytest.mark.duplicate_check
def test_duplicate_check_target(table_name):
    result = check_target_duplicates(table_name)
    assert result.passed, f"Duplicate key check failed for {table_name}. Duplicate groups={result.duplicate_groups}, Duplicate rows={result.duplicate_rows}"
