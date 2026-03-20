import pytest
from src.compare.data_compare import compare_data


@pytest.mark.data_compare
def test_data_compare_source_to_target(table_name, row_limit):
    result = compare_data(table_name, row_limit=row_limit)
    assert result.passed, f"Data comparison failed for {table_name}. Mismatched rows={result.mismatched_rows}"
