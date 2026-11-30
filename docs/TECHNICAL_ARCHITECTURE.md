# AHMDev Technical Architecture

**Status:** Architecture proposal for the next development phases  
**Current implementation:** AHMDev 0.2.0 interpreter  
**Goal:** A bilingual, general-purpose language that can also target freestanding system software, including kernels and device drivers.

This document describes the intended architecture. Items described as goals are not implemented merely because they appear here.

## 1. Design principles

1. **One language, multiple domains:** application programming and systems programming share one language and type system, with different safety and runtime profiles.
2. **Persian and English are first-class:** both keyword vocabularies map to the same syntax and semantics. Identifiers and UTF-8 strings support both scripts.
3. **Explicit control over cost:** programmers can choose managed or manually controlled memory where the target and safety rules permit it.
4. **Portable semantics, target-specific backends:** language behavior is defined independently from machine code generation.
5. **Interoperability:** provide documented C ABI interoperability before attempting to replace existing platform toolchains.
6. **Security by construction:** unsafe operations are explicit, auditable, and unavailable in safe code.
7. **Bootstrappable development:** the compiler is initially implemented in a mature host language, then progressively rewritten in AHMDev (self-hosting).

## 2. Compiler pipeline

The planned compiler pipeline is:

`source (.AHMDev) -> lexer -> parser -> AST -> name/type analysis -> typed IR -> optimization -> backend -> object/executable`

The current 0.2 interpreter has a lexer, parser, AST-like nodes, and runtime. It does **not** yet have the typed IR, optimizer, native backend, linker driver, or a production compiler.

### Frontends

- Accept UTF-8 source.
- Recognize Persian and English keyword aliases.
- Normalize keyword spellings without silently changing user identifiers.
- Preserve source spans for diagnostics, formatting, and debugging.
- Produce equivalent syntax trees for equivalent Persian and English programs.

### Intermediate representation

Introduce a stable, typed, target-independent IR. The IR must represent:

- primitive and aggregate types
- functions, calls, and control-flow blocks
- explicit memory operations and ownership/lifetime information
- checked and unchecked operations
- async/concurrency operations
- source locations for diagnostics and debugging

### Backends

**Initial native backend: LLVM.** LLVM is the first planned backend because it provides mature code generation and optimization for multiple CPU targets. It is a backend dependency, not the definition of AHMDev.

Planned targets, subject to testing and available toolchains:

- x86_64
- AArch64
- WebAssembly for supported application workloads

A future small/custom backend may be considered for specialized targets, but it must not delay the first working native compiler.

## 3. Execution profiles

AHMDev should define profiles instead of forcing one runtime model on every program.

### Managed Application Profile

- ergonomic strings, collections, and standard library
- automatic memory management
- runtime services where required
- suitable for desktop, server, automation, and application development

### Systems Profile

- explicit control over allocation and deallocation
- raw pointers and pointer arithmetic only in explicitly unsafe regions
- deterministic layout and calling conventions
- no garbage collector requirement
- no implicit dependency on an operating-system runtime
- suitable for kernels, boot components, embedded software, and drivers

### Freestanding Profile

A stricter systems target for environments with no host operating system:

- no default allocator
- no default process entry point
- no implicit standard I/O
- explicit panic and memory routines supplied by the program or platform
- target-specific startup and linker configuration

The profiles share language semantics wherever possible. Profile-specific APIs and restrictions must be documented and compiler-enforced.

## 4. Memory and safety model

The intended model is hybrid:

- Managed profile: automatic memory management.
- Systems profile: deterministic ownership/lifetime rules and explicit allocation APIs.
- Unsafe blocks: required for raw pointer arithmetic, volatile hardware access, and other operations that cannot be proven safe by the compiler.
- FFI boundaries: explicit declarations, ABI checks, and documented ownership rules.

Do not expose unrestricted memory operations in ordinary safe code. A compiler warning is not a substitute for a defined safety rule.

## 5. Type system

Planned capabilities:

- fixed-width signed and unsigned integers
- floating-point types
- booleans, characters, and UTF-8 strings
- arrays, slices, tuples, and structs
- enums and algebraic data types
- optional/result types
- functions and function pointers
- generics and traits/interfaces
- explicit pointer and reference types
- compile-time constants and layout controls for systems code

The language specification must define integer overflow, conversions, evaluation order, alignment, and data layout. These must not be left to accidental host-language behavior.

## 6. Operating-system development requirements

The language is intended to be capable of producing OS components, but an OS still requires architecture-specific startup code, linker scripts, hardware specifications, and testing.

Required language/toolchain capabilities include:

- freestanding compilation
- custom entry points and linker scripts
- fixed data layout and calling conventions
- inline or external assembly integration
- volatile memory access and memory-mapped I/O primitives
- atomics and carefully specified concurrency
- interrupt/exception ABI support
- C ABI interoperability
- object-file generation and linking
- debug symbols and emulator-friendly builds

AHMDev must prove these capabilities with small freestanding programs before being used for a complete kernel.

## 7. Standard library layers

1. **Core:** types, collections, strings, formatting, errors.
2. **Platform:** files, processes, sockets, clocks, threads.
3. **Application:** GUI, graphics, audio, database, HTTP.
4. **Systems:** allocators, atomics, synchronization, FFI, memory mapping.
5. **Freestanding:** minimal primitives with no assumed operating system.

The freestanding layer must not accidentally import application runtime components.

## 8. Toolchain and developer experience

Planned tools:

- `ahm`: run, check, build, test, format, package
- compiler driver and linker integration
- package manager with lockfiles and integrity hashes
- formatter and linter
- language server and editor support
- debugger integration and source maps
- documentation generator
- reproducible build support and signed release artifacts

## 9. Bootstrapping and self-hosting

Self-hosting is a milestone, not an assumption. The safe sequence is:

1. stabilize the language specification;
2. build a tested compiler in the current host implementation;
3. implement compiler components in AHMDev;
4. compile the AHMDev compiler with the trusted host compiler;
5. compare outputs and run the same conformance suite;
6. establish reproducible bootstrap releases.

## 10. Acceptance criteria

A feature is complete only when it has:

- a language specification
- implementation and diagnostics
- automated positive and negative tests
- cross-platform or target-specific test evidence
- security review where it affects memory, FFI, or system access
- documentation and working examples

A feature listed in this architecture is a target until those criteria are met.
