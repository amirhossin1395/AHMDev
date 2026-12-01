import os
from pathlib import Path

import pytest

from ahmdev.go_bridge import GoRuntimeUnavailable, go_call


def test_go_runtime_operations_when_built():
    binary = os.environ.get("AHMDEV_GO_BINARY")
    if not binary or not Path(binary).is_file():
        pytest.skip("Go runtime binary is not built")
    assert go_call("version") == "AHMDev Go runtime 2.14"
    assert go_call("parallel_sum", values=[1, 2, 3, 4]) == pytest.approx(10.0)
    assert go_call("parallel_map_square", values=[-2, 3, 4]) == [-4.0, 9.0, 16.0]
    assert go_call("sort_numbers", values=[3, -1, 2]) == [-1.0, 2.0, 3.0]
    stats = go_call("stats", values=[2, 4, 6])
    assert stats == {"count": 3, "sum": 12, "min": 2, "max": 6, "mean": 4}
    assert len(go_call("sha256", value="AHMDev")) == 64


def test_go_runtime_missing_binary_is_explicit():
    if os.environ.get("AHMDEV_GO_BINARY"):
        pytest.skip("CI supplied a Go binary")
    with pytest.raises(GoRuntimeUnavailable):
        go_call("version")
