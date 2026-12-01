# AHMDev 3.0 Changelog

## 3.0.0

- Established a new version directory from the compatibility-tested 2.18 implementation.
- Added a conservative lexer-aware indentation formatter.
- Added `ahm format` / `ahm fmt` and non-mutating `--check` mode for CI.
- Added `ahm new` project scaffolding with a bilingual entry point, starter manifest, README and gitignore.
- Project scaffolding refuses to overwrite non-empty directories.
- Added regression tests for formatter idempotence, braces inside strings/comments, blank lines, project layout and overwrite protection.
- Retained the 2.18 language runtime, C11/C++20 native components and Go worker.
