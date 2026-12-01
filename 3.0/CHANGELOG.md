# AHMDev 3.0 Changelog

## 3.0.0\n\n- Added a versioned portable `.ahmbc` bytecode format, compiler and verified stack-based VM.\n- Added `ahm compile` and `ahm bytecode-run` commands with execution limits and regression tests.\n\n- Added `ahm debug` interactive statement debugger with stepping, line breakpoints, variable inspection and session exit.\n- Added debugger trace hook to the interpreter and bilingual debugger documentation.\n\n- Added `ahm typecheck` / `ahm types` static analysis for explicit variable annotations, function parameter and return types, argument counts, numeric widening and repeat counters.\n- Added bilingual type-analysis documentation and regression coverage.

- Established a new version directory from the compatibility-tested 2.18 implementation.
- Added a conservative lexer-aware indentation formatter.
- Added `ahm format` / `ahm fmt` and non-mutating `--check` mode for CI.
- Added `ahm new` project scaffolding with a bilingual entry point, starter manifest, README and gitignore.
- Project scaffolding refuses to overwrite non-empty directories.
- Added regression tests for formatter idempotence, braces inside strings/comments, blank lines, project layout and overwrite protection.
- Retained the 2.18 language runtime, C11/C++20 native components and Go worker.
