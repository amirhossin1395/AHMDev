import pytest

from ahmdev.native import (
    NativeEvaluationError,
    NativeRuntimeUnavailable,
    evaluate_expression,
    native_available,
)


def test_native_engine_is_discoverable_after_build():
    if not native_available():
        pytest.skip("C++ shared library is built by the native CI job")
    assert evaluate_expression("2 ** 8 + sqrt(81)") == pytest.approx(265.0)


def test_native_engine_reports_invalid_expression_after_build():
    if not native_available():
        pytest.skip("C++ shared library is built by the native CI job")
    with pytest.raises(NativeEvaluationError):
        evaluate_expression("1 / 0")


def test_native_bridge_rejects_non_string_input():
    with pytest.raises(TypeError):
        evaluate_expression(42)
