import pytest
from benchmarks.benchmark_sorting import run_all_benchmarks


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if exitstatus == 0:
        run_all_benchmarks()