# AHMDev 2.14 development changelog

## Native foundation milestone

- Forked the compatibility-tested 1.9.1 interpreter into an isolated 2.14 version directory.
- Added a C++20 arithmetic expression engine with a small, documented C ABI.
- Added Python ctypes discovery and an optional CLI entry point.
- Added numeric constants and the sqrt, abs, min, max and pow native functions.
- Added input length, parser depth, finite-number and division-by-zero checks.
- Added native CMake tests, Python bridge tests and a cross-platform CI workflow.

## Explicitly not complete yet

Full native compilation of AHMDev programs, classes, structs, pointer semantics, static typing, modules/import, package management, language-level exception handling, async execution and sandboxed I/O are not implemented by this milestone.


## 2.14 completion work (unreleased)

- Added `class` and `struct` declarations with Persian aliases.
- Added `this` / `این`, instance fields, bound methods, and `init` / `آغاز` constructors.
- Added member access and assignment with runtime validation and regression tests.
- `struct` currently has reference semantics; value-copy semantics, inheritance, static typing, and native whole-program compilation remain future work.
- Added single inheritance for classes, inherited constructors, and method overriding.
- Added runtime-checked type annotations for variables, parameters, and function return values, including Persian type aliases.

## Multi-language runtime milestone (unreleased)

- Added a separately compiled C11 runtime for checked signed 64-bit arithmetic and bounded input validation.
- Connected the C11 runtime to the C++20 shared engine; added an exported integer-operation ABI and Python ctypes bridge.
- Added native CLI command `ahm native-int` and C-specific unit tests.
- Expanded the Go worker with bounded parallel map, numeric statistics and sorting operations, plus bridge tests.
- Updated the build to compile and test C11 and C++20 as distinct language targets.


## 2.18.0

- Added namespaced module imports with the as keyword and Persian alias به_عنوان.
- Added isolated module environments; module functions and classes retain their defining environment.
- Added per-run caching for namespaced modules.
- Rejects module alias collisions instead of silently overwriting existing names.
- Restricts nested imports to the original project root.
- Preserves legacy imports without aliases for backward compatibility.
- Carries forward the C11, C++20 and Go runtime components from 2.14.
