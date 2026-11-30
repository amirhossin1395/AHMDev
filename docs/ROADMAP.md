# AHMDev Roadmap

This roadmap separates implemented features from planned work. A checkbox is marked complete only after implementation, tests, and documentation exist.

## 0.2.0: Interpreter foundation (implemented)
- [x] Lexer and parser
- [x] Variables, expressions, arrays
- [x] Conditions, while loops, and functions
- [x] CLI and REPL
- [x] Persian and English documentation and initial tests

## 0.3: Language correctness and core semantics
- [ ] Versioned language specification and conformance suite
- [ ] Correct lexical scopes and closure behavior
- [ ] For loops, break, and continue
- [ ] Dictionaries, indexing, and member access
- [ ] Structured errors and exception handling
- [ ] Better diagnostics with source spans and suggestions
- [ ] Defined numeric, string, equality, and evaluation semantics
- [ ] Optional static type checking

## 0.4: Modules and standard library
- [ ] Module/import system with cycle detection
- [ ] Package manager, lockfile, integrity hashes, and version constraints
- [ ] Core collections, strings, formatting, and error/result types
- [ ] File, path, process, clock, and networking APIs with explicit permissions
- [ ] Formatter, linter, and language server
- [ ] API documentation generator

## 0.5: Developer tooling and runtime
- [ ] Bytecode format and verified virtual machine
- [ ] Debugger and step-through execution
- [ ] Editor syntax highlighting and completion
- [ ] Profiling and benchmark suite
- [ ] Stable FFI boundary and initial C ABI experiments
- [ ] Managed memory/runtime design

## 0.6: Typed compiler foundation
- [ ] Separate AST and semantic analysis from interpreter implementation
- [ ] Type system: fixed-width integers, floats, structs, enums, and generics
- [ ] Typed intermediate representation (IR) and verifier
- [ ] Backend abstraction and target configuration
- [ ] LLVM backend prototype for one host target
- [ ] Native object generation and link/run integration

## 0.7: Native application compiler
- [ ] Native executable builds for x86_64
- [ ] ABI and C interoperability tests
- [ ] Optimization levels and debug information
- [ ] Cross-compilation experiments for AArch64
- [ ] Build system and reproducible artifacts

## 0.8: Systems programming profile
- [ ] Explicit pointer and reference model
- [ ] Ownership/lifetime rules and scoped unsafe operations
- [ ] Manual allocation APIs and allocator interfaces
- [ ] Struct layout, alignment, calling conventions, and atomics
- [ ] Volatile access and memory-mapped I/O primitives
- [ ] Inline/external assembly interface
- [ ] Freestanding compilation without the managed runtime
- [ ] Custom entry points and linker-script support

## 0.9: Freestanding proof of capability
- [ ] Build and link a minimal freestanding image
- [ ] Boot a tiny AHMDev program in an emulator
- [ ] Serial-console output without an operating-system runtime
- [ ] Basic memory primitives and allocator
- [ ] Interrupt and timer demonstration on a documented target
- [ ] C ABI driver-interface demonstration

## 1.0: Stable language and native toolchain
- [ ] Versioned language specification and compatibility policy
- [ ] Stable compiler, IR, and supported target matrix
- [ ] Security review for unsafe code, FFI, and package supply chain
- [ ] Automated conformance, regression, and performance tests
- [ ] Signed packages and reproducible release process

## 2.x: Self-hosting and ecosystem
- [ ] Implement compiler components in AHMDev
- [ ] Bootstrap compiler with host compiler
- [ ] Reproducible self-hosted compiler builds
- [ ] Mature package ecosystem and standard library
- [ ] Production debugger, IDE/LSP, formatter, and profiler

## 3.x: Operating-system and platform development
- [ ] Documented kernel-development target and ABI
- [ ] Kernel support libraries and platform packages
- [ ] Boot, memory, interrupt, and driver examples
- [ ] Build and test a small experimental kernel in an emulator
- [ ] Expand platform support based on tested hardware and toolchains

## Long-term application domains
- [ ] Desktop and GUI applications
- [ ] WebAssembly and web applications
- [ ] Mobile applications
- [ ] Game development and graphics
- [ ] Scientific computing and AI integrations
- [ ] AHMDesktopOS integration

## Milestone policy
AHMDev is not equivalent to Python or C merely because a feature is listed here. Each milestone requires working code, tests, documentation, and demonstrated builds. Operating-system development additionally requires successful freestanding builds and emulator/hardware validation.