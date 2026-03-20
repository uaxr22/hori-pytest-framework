import pytest


def pytest_addoption(parser):
    parser.addoption("--table", action="store", default="HEADLEAS", help="Table name to test")
    parser.addoption("--row-limit", action="store", default=None, help="Optional row limit")


@pytest.fixture
def table_name(request):
    return request.config.getoption("--table")


@pytest.fixture
def row_limit(request):
    return request.config.getoption("--row-limit")
