"""AHMDev 3.0 command line interface."""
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
from .formatter import format_source
from .project import create_project
from .typechecker import check_source
from .debugger import Debugger, DebuggerExit
from .bytecode import compile_source, save_bytecode, load_bytecode
from .vm import BytecodeVM
from .runtime import Interpreter


def read_source(filename):
    path = Path(filename)
    if path.suffix.casefold() != ".ahmdev":
        raise AHMDevError("پسوند رسمی فایل برنامه .ahmdev است")
    return path.read_text(encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ahm", description="AHMDev programming language")
    parser.add_argument("--version", action="version", version=f"AHMDev {__version__}")
    commands = parser.add_subparsers(dest="command")
    compile_cmd = commands.add_parser("compile", help="Compile source to portable bytecode")
    compile_cmd.add_argument("file")
    compile_cmd.add_argument("-o", "--output")
    bytecode_cmd = commands.add_parser("bytecode-run", help="Execute a compiled .ahmbc file")
    bytecode_cmd.add_argument("file")
    run_cmd = commands.add_parser("run", help="Run a source file")
    run_cmd.add_argument("file")
    debug_cmd = commands.add_parser("debug", help="Run an interactive statement debugger")
    debug_cmd.add_argument("file")
    check_cmd = commands.add_parser("check", help="Validate source syntax")
    check_cmd.add_argument("file")
    typecheck_cmd = commands.add_parser("typecheck", aliases=["types"], help="Statically check declared types")
    typecheck_cmd.add_argument("file")
    commands.add_parser("repl", help="Start interactive mode")
    commands.add_parser("native-info", help="Show optional native engine status")
    native_cmd = commands.add_parser("native-eval", help="Evaluate a numeric expression with C++")
    native_cmd.add_argument("expression")
    integer_cmd = commands.add_parser("native-int", help="Run checked int64 arithmetic in C")
    integer_cmd.add_argument("operation", choices=("add", "sub", "mul", "div", "mod"))
    integer_cmd.add_argument("left", type=int)
    integer_cmd.add_argument("right", type=int)
    format_cmd = commands.add_parser("format", aliases=["fmt"], help="Format an AHMDev source file")
    format_cmd.add_argument("file")
    format_cmd.add_argument("--check", action="store_true", help="Check formatting without writing")
    format_cmd.add_argument("--indent-width", type=int, default=4)
    new_cmd = commands.add_parser("new", help="Create a new AHMDev project")
    new_cmd.add_argument("directory")
    go_cmd = commands.add_parser("go-call", help="Call an explicit operation in the optional Go runtime")
    go_cmd.add_argument("operation")
    go_cmd.add_argument("value", nargs="?")
    args = parser.parse_args(argv)
    try:
        if args.command == "compile":
            source = read_source(args.file)
            code = compile_source(source, name=Path(args.file).stem)
            output_path = Path(args.output) if args.output else Path(args.file).with_suffix(".ahmbc")
            save_bytecode(code, output_path)
            print(f"Bytecode ساخته شد: {output_path}")
        elif args.command == "bytecode-run":
            BytecodeVM().run_file(args.file)
        elif args.command == "run":
            Interpreter().run_file(args.file)
        elif args.command == "debug":
            debugger = Debugger()
            try:
                Interpreter(trace_hook=debugger.trace).run_file(args.file)
            except DebuggerExit:
                print("اجرای برنامه توسط دیباگر متوقف شد. / Debug session stopped.")
        elif args.command == "check":
            parse(read_source(args.file))
            print("ساختار برنامه معتبر است. / Syntax is valid.")
        elif args.command in ("typecheck", "types"):
            diagnostics = check_source(read_source(args.file))
            if diagnostics:
                for diagnostic in diagnostics:
                    print(diagnostic, file=sys.stderr)
                return 1
            print("بررسی ایستای نوع‌ها موفق بود. / Static type check passed.")
        elif args.command in ("format", "fmt"):
            path = Path(args.file)
            if path.suffix.casefold() != ".ahmdev":
                raise AHMDevError("پسوند رسمی فایل برنامه .ahmdev است")
            if not 1 <= args.indent_width <= 8:
                raise AHMDevError("عرض تورفتگی باید بین 1 تا 8 باشد")
            original = path.read_text(encoding="utf-8")
            formatted = format_source(original, indent_width=args.indent_width)
            if args.check:
                if original != formatted:
                    print("قالب‌بندی فایل نیاز به اصلاح دارد. / Formatting is required.")
                    return 1
                print("قالب‌بندی معتبر است. / Formatting is valid.")
            elif original != formatted:
                path.write_text(formatted, encoding="utf-8")
                print("فایل قالب‌بندی شد. / File formatted.")
            else:
                print("فایل از قبل قالب‌بندی شده است. / File is already formatted.")
        elif args.command == "new":
            created = create_project(args.directory)
            print(f"پروژه ساخته شد: {created}")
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
