# AHMDev 1.00

**Status: active development build, not yet a stable release.**

AHMDev is a bilingual Persian/English programming language. Source files use the exact `.AHMDev` extension. This directory contains the independent 1.00 interpreter line.

## Requirements
- Python 3.10 or newer
- No third-party runtime dependencies

## Install and test
```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## Run
```bash
ahm --version
ahm run examples/loops.AHMDev
ahm check examples/loops.AHMDev
ahm repl
```

## Language features in this development build

- Persian and English keywords and identifiers
- Variables, functions, return values, arithmetic and logical operators
- `if` / `else`, `while`, `for`, `break`, and `continue`
- Arrays, indexed reads and writes, and nested arrays
- Dictionary literals, indexed reads and writes
- Built-ins: `len`, `str`, `int`, `float`, `type`, `range`, `input`, `keys`, `values`, `has`, `push`, `append`, `pop`, `remove`, `contains`, `sum`, `min`, `max`, `abs`, `round`, and `sorted`, with Persian aliases for common operations
- UTF-8 source, line/column syntax and runtime errors
- Execution-step, call-depth, and collection-size limits

## Examples

See [collections.AHMDev](examples/collections.AHMDev) for a runnable arrays/dictionaries example.

```ahm
let scores = [10, 20, 30]
scores[1] = 25
push(scores, 40)
print scores[-1]

let person = {"name": "Amir", "active": true}
person["score"] = 100
print person["name"]
print has(person, "score")
print keys(person)
```

Persian syntax works in the same program:

```ahm
بگذار دانش‌آموز = {"نام": "آرمان", "نمره": ۱۹}
چاپ دانش‌آموز["نام"]
```

## GitHub language statistics

The repository includes a `.gitattributes` mapping for `.AHMDev` source files. GitHub's language statistics are powered by GitHub Linguist. A repository-level override cannot register a brand-new language that Linguist does not yet know. Official AHMDev identification therefore requires an accepted Linguist language definition and grammar. Until then, GitHub may not show AHMDev as a separate language in the repository statistics.

## Scope and limitations

This is an interpreter development build, not a native compiler. Static typing, modules, package management, a complete standard library, LLVM/native code generation, self-hosting, kernel compilation, and driver development are not implemented yet. Do not describe these roadmap items as existing features.

## License

MIT. See the repository license.
