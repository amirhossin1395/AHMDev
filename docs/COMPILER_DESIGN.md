# AHMDev Compiler Design

**Status:** Planned compiler design. The current 0.2.0 release is an interpreter.

## 1. Initial implementation strategy

Use a staged compiler:

- Frontend: AHMDev lexer, parser, name resolution, and type checker.
- IR: typed, target-independent intermediate representation.
- Backend: LLVM initially, behind a backend interface.
- Link: platform linker integration with explicit target configuration.
- Runtime: optional managed runtime for application profile; no mandatory runtime for freestanding profile.

LLVM is the first backend choice, not a requirement that every future target use LLVM.

## 2. Proposed repository layout

The layout below is a target structure. Directories should be added when their first implementation lands.

```text
src/ahmdev/
  frontend/
    lexer.py
    parser.py
    ast.py
    diagnostics.py
  semantics/
    resolver.py
    types.py
    checker.py
  ir/
    model.py
    verify.py
  compiler/
    pipeline.py
    targets.py
    linker.py
    backends/
      base.py
      llvm.py
  runtime/
    managed/
    systems/
    freestanding/
  cli/
```

The existing 0.2 modules should be migrated incrementally with compatibility tests. Do not perform a large rewrite before a conformance suite exists.

## 3. Compiler phases

1. Decode UTF-8 and tokenize while preserving source spans.
2. Parse into a stable AST.
3. Resolve names and imports.
4. Type-check expressions, functions, and data layouts.
5. Lower to typed IR.
6. Verify IR invariants.
7. Run well-defined optimization passes.
8. Lower to the selected backend.
9. Produce object files or supported executable artifacts.
10. Link against only the runtime and platform components required by the selected profile.

## 4. Backend interface

Every backend should implement a common contract:

- report supported targets and features;
- accept verified IR;
- emit object code or a documented intermediate artifact;
- provide debug/source mapping where supported;
- return structured diagnostics;
- never silently ignore unsupported language constructs.

## 5. Reproducibility and testing

- Pin and document compiler/backend versions.
- Keep golden tests for generated IR and diagnostics.
- Run language conformance tests independently of backend tests.
- Test native outputs in emulators/containers where appropriate.
- Verify that freestanding builds do not link managed runtime components.
- Record target triple, ABI, linker, and build flags in build metadata.

## 6. Non-goals for the first compiler milestone

The first native compiler does not need to implement every planned feature. Its first useful milestone is a small, well-specified subset that can compile, link, and execute deterministic programs on one supported host target. Freestanding support follows only after native object generation and ABI tests are reliable.
