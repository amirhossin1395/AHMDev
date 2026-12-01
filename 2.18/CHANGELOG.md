# AHMDev 2.18 Changelog

This changelog records the implementation milestones carried into the 2.18 release.

## 2.14 Native foundation

- Forked the compatibility-tested 1.9.1 interpreter into an isolated 2.14 version directory.
- Added a C++20 arithmetic expression engine with a small, documented C ABI.
- Added Python ctypes discovery and an optional CLI entry point.
- Added numeric constants and the sqrt, abs, min, max and pow native functions.
- Added input length, parser depth, finite-number and division-by-zero checks.
- Added native CMake tests, Python bridge tests and a cross-platform CI workflow.

## 2.14 Language and runtime milestones

- Added `class` and `struct` declarations with Persian aliases.
- Added `this` / `این`, instance fields, bound methods, and `init` / `آغاز` constructors.
- Added member access and assignment with runtime validation and regression tests.
- Added single inheritance for classes, inherited constructors, and method overriding.
- Added runtime-checked type annotations for variables, parameters, and function return values, including Persian type aliases.
- Added a separately compiled C11 runtime for checked signed 64-bit arithmetic and bounded input validation.
- Connected the C11 runtime to the C++20 shared engine; added an exported integer-operation ABI and Python ctypes bridge.
- Added native CLI command `ahm native-int` and C-specific unit tests.
- Expanded the Go worker with bounded parallel map, numeric statistics and sorting operations, plus bridge tests.

## 2.18.0

- Added namespaced module imports with the `as` keyword and Persian alias `به_عنوان`.
- Added isolated module environments; module functions and classes retain their defining environment.
- Added per-run caching for namespaced modules.
- Rejects module alias collisions instead of silently overwriting existing names.
- Restricts nested imports to the original project root.
- Preserves legacy imports without aliases for backward compatibility.
- Carries forward the C11, C++20 and Go runtime components from 2.14.

## 2.18 maintenance additions

- Added end-to-end examples for nested namespaced imports.
- Added regression tests for nested imports, circular import rejection, and module-private closure scope.
- Clarified package metadata and release documentation.
