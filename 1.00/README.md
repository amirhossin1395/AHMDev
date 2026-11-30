# AHMDev 1.00

**Status: development build, not yet a stable release.**

AHMDev 1.00 is an independently packaged interpreter snapshot. It supports Persian and English syntax and introduces bounded `for` iteration with `break` and `continue`.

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

## Loop syntax
```ahm
for item in [10, 20, 30] {
    print item
}

برای عدد در range(5) {
    اگر عدد == 3 {
        ادامه
    }
    چاپ عدد
}
```

`for` accepts arrays, tuples, strings, and ranges. Iterations are capped at 100,000 elements. `break` and `continue` are valid only inside loops.

## Scope of this build
This is an interpreter development build, not a native compiler. Native code generation, LLVM integration, self-hosting, kernel compilation, and driver development are not implemented. The stable 1.00 release gate remains open until the complete conformance suite and release checks pass.
