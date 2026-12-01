import pytest

from ahmdev.native import (
    NativeEvaluationError,
    NativeRuntimeUnavailable,
    evaluate_expression,
    native_available,
    evaluate_integer_operation,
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


def test_c_runtime_checked_integer_operations_when_built():
    if not native_available():
        pytest.skip("C11 runtime is built by the native CI job")
    assert evaluate_integer_operation("add", 20, 22) == 42
    assert evaluate_integer_operation("mul", -7, 6) == -42
    assert evaluate_integer_operation("mod", -43, 6) == -1


def test_c_runtime_reports_division_by_zero_and_overflow_when_built():
    if not native_available():
        pytest.skip("C11 runtime is built by the native CI job")
    with pytest.raises(ZeroDivisionError):
        evaluate_integer_operation("div", 1, 0)
    with pytest.raises(OverflowError):
        evaluate_integer_operation("add", 2**63 - 1, 1)
    with pytest.raises(OverflowError):
        evaluate_integer_operation("mul", -(2**63), -1)


def test_c_runtime_rejects_non_integer_operands():
    with pytest.raises(TypeError):
        evaluate_integer_operation("add", True, 1)
