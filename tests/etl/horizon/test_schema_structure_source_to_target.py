import pytest
from src.compare.schema_compare import compare_schema


@pytest.mark.schema_compare
def test_schema_structure_source_to_target(table_name):
    result = compare_schema(table_name)
    assert result.passed, f"Schema comparison failed for {table_name}. Summary: {result.summary}"
