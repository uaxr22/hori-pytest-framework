import pytest
from src.compare.record_count_compare import compare_record_count


@pytest.mark.record_count
def test_record_count_source_to_target(table_name):
    result = compare_record_count(table_name)
    assert result.passed, f"Record count comparison failed for {table_name}. Source count={result.source_count}, Target count={result.target_count}"
