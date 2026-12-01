# AHMDev 3.0 Bytecode Compiler and Virtual Machine

The backend compiles AHMDev source into a portable, versioned JSON `.ahmbc` bytecode file. The bytecode can be executed without parsing the original source.

## Usage

```bash
python -m pip install -e .
ahm compile main.AHMDev
ahm bytecode-run main.ahmbc
```

Choose an output path with `ahm compile main.AHMDev -o build/program.ahmbc`.

## Supported language features

Variables and assignment, print, expressions and operators, logical short-circuiting, arrays and dictionaries, indexing and indexed assignment, built-in and AHMDev function calls, if, while, do-while, repeat, loop, for, break, continue and return.

Bytecode is validated before execution. The VM enforces instruction, call-depth, collection, string and integer-size limits.

## Current limitations

Classes and inheritance, attributes and methods, module imports, try/catch/finally and throw are not implemented in this initial backend. The compiler reports unsupported constructs explicitly. The existing interpreter remains available for the full currently implemented language surface.

This is a bytecode VM, not a native machine-code executable backend. Native code generation and self-hosting remain future work.
