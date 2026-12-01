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
    assert len(go_call("sha256", value="AHMDev")) == 64


def test_go_runtime_missing_binary_is_explicit():
    if os.environ.get("AHMDEV_GO_BINARY"):
        pytest.skip("CI supplied a Go binary")
    with pytest.raises(GoRuntimeUnavailable):
        go_call("version")
