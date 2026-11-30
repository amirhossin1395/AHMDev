# AHMDev Systems Programming Specification

**Status:** Planned specification; not implemented in AHMDev 0.2.0.

This document defines what AHMDev must eventually support to write boot components, kernels, embedded programs, and device drivers.

## 1. Required build modes

| Mode | Runtime | Memory | Intended use |
| --- | --- | --- | --- |
| `managed` | Managed runtime allowed | Automatic | Desktop, server, general applications |
| `systems` | Minimal runtime optional | Explicit allocation and ownership | Embedded and low-level software |
| `freestanding` | No OS runtime assumed | Supplied by program/platform | Boot code and kernels |

These are proposed build profiles. They are not valid compiler flags until implemented and documented by the compiler.

## 2. Required language features

- fixed-width types: `i8/i16/i32/i64/i128` and `u8/u16/u32/u64/u128`
- pointer-sized `isize/usize`
- `f32/f64`, `bool`, and `void`/unit
- structs, enums, unions with explicit unsafe rules
- pointers, references, slices, and explicit lifetimes or an equivalent verified ownership model
- explicit alignment, representation, and layout attributes
- checked arithmetic by default with explicit wrapping operations
- atomics and volatile operations with defined semantics
- C ABI declarations and exported symbols
- inline assembly or a documented external assembly interface
- compile-time constants and conditional compilation
- custom entry points and panic handlers

Exact syntax must be finalized in the language specification before implementation.

## 3. Hardware and memory access

Hardware access must be target-specific and explicit. The implementation must define:

- volatile reads and writes for memory-mapped registers
- alignment and access-width requirements
- atomic ordering guarantees
- interrupt-safe synchronization primitives
- memory barriers
- allocator interfaces and allocation failure behavior

Ordinary pointer reads and writes must not silently be treated as volatile hardware access.

## 4. Link and boot integration

A usable systems toolchain needs more than a compiler backend:

- object-file output for the selected target
- linker driver or documented linker invocation
- linker-script support
- target triple and ABI selection
- configurable entry point
- startup assembly or equivalent platform bootstrap
- symbol visibility and section placement
- debug information

Boot protocols and firmware interfaces are platform-specific. They belong in documented platform support packages, not hidden assumptions in the language core.

## 5. C interoperability

C interoperability is an early practical bridge to existing kernels and drivers. It requires:

- exact C ABI calling conventions per target
- compatible primitive and aggregate layouts
- explicit imports and exports
- ownership and lifetime rules across the boundary
- tests that compile and link small C/AHMDev programs both ways

FFI must be considered unsafe unless a declaration can be fully checked.

## 6. Proof-of-capability milestones

The systems profile is not considered usable until these tests pass on a documented emulator or physical target:

1. compile a freestanding object with no application runtime;
2. link a minimal image with a custom linker script;
3. boot a tiny program in an emulator and write to a serial console;
4. implement a basic allocator and memory primitives;
5. demonstrate interrupts and a timer using a documented target;
6. implement a small driver interface;
7. build a minimal kernel component using only AHMDev plus explicitly documented assembly/FFI.

Only after these milestones should AHMDev be used as the primary language for a larger operating-system kernel.

## 7. Safety boundary

Systems programming is powerful and inherently risky. Unsafe operations must be visibly marked, narrowly scoped, and documented. The compiler must not claim memory safety for code that uses unchecked pointers or hardware access.
