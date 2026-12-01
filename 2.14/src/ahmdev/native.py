"""Optional ctypes bridge to the AHMDev C++20 native expression engine."""
from __future__ import annotations

import ctypes
import os
import platform
from pathlib import Path


class NativeRuntimeUnavailable(RuntimeError):
    """Raised when the optional native shared library has not been built."""


class NativeEvaluationError(ValueError):
    """Raised when the native engine rejects an expression."""


def _candidate_paths():
    override = os.environ.get("AHMDEV_NATIVE_LIBRARY")
    if override:
        yield Path(override)
    root = Path(__file__).resolve().parents[2]
    build = root / "native" / "build"
    system = platform.system()
    names = (
        ["ahmdev_native.dll", "libahmdev_native.dll"]
        if system == "Windows"
        else ["libahmdev_native.dylib"]
        if system == "Darwin"
        else ["libahmdev_native.so"]
    )
    for name in names:
        yield build / name
        yield build / "Release" / name
        yield build / "lib" / name


def _load_library():
    for path in _candidate_paths():
        if path.is_file():
            library = ctypes.CDLL(str(path))
            function = library.ahm_eval_expression
            function.argtypes = [
                ctypes.c_char_p,
                ctypes.POINTER(ctypes.c_double),
                ctypes.POINTER(ctypes.c_char),
                ctypes.c_size_t,
            ]
            function.restype = ctypes.c_int
            integer_function = library.ahm_eval_integer_operation
            integer_function.argtypes = [ctypes.c_char_p, ctypes.c_int64, ctypes.c_int64, ctypes.POINTER(ctypes.c_int64)]
            integer_function.restype = ctypes.c_int
            return library
    raise NativeRuntimeUnavailable(
        "هستهٔ بومی ساخته نشده است؛ ابتدا دستورهای CMake در پوشهٔ native را اجرا کنید."
    )


def native_available() -> bool:
    try:
        _load_library()
        return True
    except (OSError, NativeRuntimeUnavailable):
        return False


def evaluate_expression(expression: str) -> float:
    if not isinstance(expression, str):
        raise TypeError("عبارت باید رشته باشد")
    encoded = expression.encode("utf-8")
    result = ctypes.c_double()
    error = ctypes.create_string_buffer(512)
    try:
        library = _load_library()
    except OSError as exc:
        raise NativeRuntimeUnavailable(f"بارگذاری هستهٔ بومی ناموفق بود: {exc}") from exc
    status = library.ahm_eval_expression(
        encoded, ctypes.byref(result), error, ctypes.sizeof(error)
    )
    if status != 0:
        message = error.value.decode("utf-8", errors="replace") or "خطای نامشخص هستهٔ بومی"
        raise NativeEvaluationError(message)
    return result.value


def evaluate_integer_operation(operation: str, left: int, right: int) -> int:
    """Run checked signed-64-bit arithmetic in the C11 runtime."""
    if operation not in {"add", "sub", "mul", "div", "mod"}:
        raise ValueError("عملیات صحیح پشتیبانی نمی‌شود")
    if isinstance(left, bool) or not isinstance(left, int):
        raise TypeError("عملوند اول باید عدد صحیح باشد")
    if isinstance(right, bool) or not isinstance(right, int):
        raise TypeError("عملوند دوم باید عدد صحیح باشد")
    if not -(2**63) <= left < 2**63 or not -(2**63) <= right < 2**63:
        raise OverflowError("عملوند خارج از بازهٔ int64 است")
    try:
        library = _load_library()
    except OSError as exc:
        raise NativeRuntimeUnavailable(f"بارگذاری هستهٔ بومی ناموفق بود: {exc}") from exc
    result = ctypes.c_int64()
    status = library.ahm_eval_integer_operation(
        operation.encode("ascii"), left, right, ctypes.byref(result)
    )
    if status == 2:
        raise ZeroDivisionError("تقسیم یا باقیمانده بر صفر مجاز نیست")
    if status == 3:
        raise OverflowError("نتیجه از بازهٔ signed 64-bit خارج شد")
    if status != 0:
        raise NativeEvaluationError("عملیات صحیح نامعتبر است")
    return result.value
