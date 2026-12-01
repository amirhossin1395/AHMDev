# AHMDev 2.14 native runtime

## Current architecture

AHMDev 2.14 retains the compatibility interpreter from 1.9.1 and adds an optional C++20 shared library. The boundary uses a small C ABI so Python does not depend on compiler-specific C++ ABI details.

## Build

```bash
cmake -S native -B native/build -DCMAKE_BUILD_TYPE=Release
cmake --build native/build --config Release
ctest --test-dir native/build --output-on-failure
```

## API

`ahm_eval_expression` accepts a numeric expression and writes its result to an output pointer. Status 0 means success, 1 means invalid arguments, and 2 means a parse or evaluation error. An optional error buffer receives a UTF-8 message.

Supported functions: `sqrt`, `abs`, `min`, `max`, `pow`; constants: `pi`, `e`.

## Scope

This is not yet a full AHMDev compiler. It evaluates numeric expressions only. Variables, strings, arrays, classes, pointer semantics, file/network access and process execution are not part of this native engine. Input is limited to 4096 bytes and parser nesting to 128 levels.
