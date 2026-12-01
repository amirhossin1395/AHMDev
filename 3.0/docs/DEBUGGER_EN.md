# AHMDev 3.0 Interactive Debugger

## Usage

```bash
ahm debug src/main.AHMDev
```

The debugger pauses at language statements. Available commands:

| Command | Action |
|---|---|
| `s` / `step` | Execute one statement and pause at the next |
| `c` / `continue` | Continue until a breakpoint or program end |
| `b 12` | Set a breakpoint on line 12 |
| `p name` | Inspect a variable |
| `locals` | Show variables in the current environment |
| `help` | Show command help |
| `q` | Quit the debug session |

Breakpoints are line-based. Multiple statements on one source line may produce multiple stops.

## Current scope

This release provides statement-level stepping, line breakpoints and variable inspection. Arbitrary expression evaluation, interactive call-stack navigation, watch expressions, conditional breakpoints and a graphical debugger are not included yet.
