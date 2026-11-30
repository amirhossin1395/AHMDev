"""AHMDev command line interface."""
import argparse
import sys
from pathlib import Path
from . import __version__
from .errors import AHMDevError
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
    args = parser.parse_args(argv)
    try:
        if args.command == "run":
            Interpreter().run(read_source(args.file))
        elif args.command == "check":
            parse(read_source(args.file))
            print("ساختار برنامه معتبر است. / Syntax is valid.")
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
    except (AHMDevError, OSError, UnicodeError) as error:
        print(f"خطا / Error: {error}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
