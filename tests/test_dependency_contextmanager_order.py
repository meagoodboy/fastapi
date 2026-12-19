import os
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "order",
    [
        ("test_sync_async_state", "test_async_state"),
        ("test_async_state", "test_sync_async_state"),
    ],
)
def test_dependency_contextmanager_test_order(order):
    test_file = Path(__file__).with_name("test_dependency_contextmanager.py")
    nodeids = [f"{test_file}::{name}" for name in order]
    env = {**os.environ, "PYTEST_ADDOPTS": ""}
    command = [
        sys.executable,
        "-m",
        "pytest",
        "-q",
        "-p",
        "no:randomly",
        "-p",
        "no:xdist",
        *nodeids,
    ]
    result = subprocess.run(command, capture_output=True, encoding="utf-8", env=env)
    assert result.returncode == 0, result.stdout + result.stderr
