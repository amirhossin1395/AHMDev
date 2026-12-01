"""Optional, capability-limited bridge to the AHMDev Go runtime."""
from __future__ import annotations

import json
import os
import platform
import subprocess
from pathlib import Path


class GoRuntimeUnavailable(RuntimeError):
    """Raised when the optional Go worker is not built."""


class GoRuntimeError(RuntimeError):
    """Raised when the Go worker rejects a request."""


def _candidate_paths():
    override = os.environ.get("AHMDEV_GO_BINARY")
    if override:
        yield Path(override)
    root = Path(__file__).resolve().parents[2]
    base = root / "go"
    name = "ahmgo.exe" if platform.system() == "Windows" else "ahmgo"
    yield base / name
    yield base / "ahmgo"
    yield base / "bin" / name


def _binary():
    for path in _candidate_paths():
        if path.is_file():
            return path
    raise GoRuntimeUnavailable("هستهٔ Go ساخته نشده است؛ ابتدا 2.14/go را build کنید.")


def go_call(operation: str, values=None, value: str = ""):
    request = {"op": str(operation)}
    if values is not None:
        request["values"] = [float(item) for item in values]
    if value != "":
        request["value"] = str(value)
    try:
        completed = subprocess.run(
            [str(_binary())],
            input=json.dumps(request, ensure_ascii=False) + "\n",
            text=True,
            capture_output=True,
            timeout=3,
            check=False,
        )
    except subprocess.TimeoutExpired as error:
        raise GoRuntimeError("اجرای Go از زمان مجاز عبور کرد") from error
    except OSError as error:
        raise GoRuntimeError(f"اجرای Go ناموفق بود: {error}") from error
    if completed.returncode != 0:
        raise GoRuntimeError(completed.stderr.strip() or "هستهٔ Go با خطا متوقف شد")
    try:
        response = json.loads(completed.stdout)
    except json.JSONDecodeError as error:
        raise GoRuntimeError("پاسخ Go معتبر نیست") from error
    if not response.get("ok"):
        raise GoRuntimeError(str(response.get("error", "خطای نامشخص Go")))
    return response.get("version") if operation == "version" else response.get("result")
