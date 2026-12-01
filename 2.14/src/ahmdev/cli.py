"""AHMDev 2.14 command line interface."""
import argparse
import sys
from pathlib import Path

from . import __version__
from .errors import AHMDevError
from .go_bridge import GoRuntimeError, GoRuntimeUnavailable, go_call
from .native import (
    NativeEvaluationError,
    NativeRuntimeUnavailable,
    evaluate_expression,
    evaluate_integer_operation,
    native_available,
)
from .parser import parse
from .runtime import Interpreter


def read_source(filename):
    path = Path(filename)
    if path.suffix != ".AHMDev":
        raise AHMDevError("پسوند فایل برنامه باید دقیقاً .AHMDev باشد")
    return path.read_text(encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ahm", description="AHMDev programming language")
    parser.add_argument("--version", action="version", version=f"AHMDev {__version__}")
    commands = parser.add_subparsers(dest="command")
    run_cmd = commands.add_parser("run", help="Run a source file")
    run_cmd.add_argument("file")
    check_cmd = commands.add_parser("check", help="Validate source syntax")
    check_cmd.add_argument("file")
    commands.add_parser("repl", help="Start interactive mode")
    commands.add_parser("native-info", help="Show optional native engine status")
    native_cmd = commands.add_parser("native-eval", help="Evaluate a numeric expression with C++")
    native_cmd.add_argument("expression")
    integer_cmd = commands.add_parser("native-int", help="Run checked int64 arithmetic in C")
    integer_cmd.add_argument("operation", choices=("add", "sub", "mul", "div", "mod"))
    integer_cmd.add_argument("left", type=int)
    integer_cmd.add_argument("right", type=int)
    go_cmd = commands.add_parser("go-call", help="Call an explicit operation in the optional Go runtime")
    go_cmd.add_argument("operation")
    go_cmd.add_argument("value", nargs="?")
    args = parser.parse_args(argv)
    try:
        if args.command == "run":
            Interpreter().run_file(args.file)
        elif args.command == "check":
            parse(read_source(args.file))
            print("ساختار برنامه معتبر است. / Syntax is valid.")
        elif args.command == "native-info":
            if native_available():
                print("هستهٔ بومی C++20 آماده است. / Native engine is available.")
            else:
                print("هستهٔ بومی ساخته نشده است. / Native engine is not built.")
                return 2
        elif args.command == "native-eval":
            print(evaluate_expression(args.expression))
        elif args.command == "native-int":
            print(evaluate_integer_operation(args.operation, args.left, args.right))
        elif args.command == "go-call":
            if args.operation == "version":
                print(go_call("version"))
            elif args.operation in ("sha256", "parse_int"):
                print(go_call(args.operation, value=args.value or ""))
            else:
                raise AHMDevError("برای عملیات Go غیررشته‌ای از API زبان استفاده کنید")
        else:
            print(f"AHMDev {__version__} | exit برای خروج")
            vm = Interpreter()
            while True:
                try:
                    line = input("ahm> ")
                except (EOFError, KeyboardInterrupt):
                    print()
                    return 0
                if line.strip() in ("exit", "quit"):
                    return 0
                if line.strip():
                    try:
                        vm.run(line)
                    except AHMDevError as error:
                        print(f"خطا / Error: {error}", file=sys.stderr)
        return 0
    except (AHMDevError, NativeEvaluationError, NativeRuntimeUnavailable, GoRuntimeError, GoRuntimeUnavailable, OSError, UnicodeError, OverflowError, ZeroDivisionError, TypeError, ValueError) as error:
        print(f"خطا / Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
