# AHMDev 3.0

**AHMDev 3.0 is a bilingual Persian/English programming language release focused on a safer developer workflow, project scaffolding, and source formatting.**

نسخهٔ 3.0 بر پایهٔ موتور سازگار 2.18 ساخته شده است. قابلیت‌های قبلی زبان، ماژول‌های مستقل، مدل شی‌گرا و اجزای اختیاری C11، C++20 و Go حفظ شده‌اند.

## What's new

- `ahm new <directory>`: create a ready-to-run project structure.
- `ahm format <file.ahmdev>` (or `ahm fmt`): normalize indentation using lexer tokens.
- `ahm format --check <file.ahmdev>`: verify formatting in CI without modifying files.\n- `ahm typecheck <file.ahmdev>`: statically validate declared variable and function types before running.\n- `ahm debug <file.ahmdev>`: step through statements, set line breakpoints and inspect variables.\n- `ahm compile <file.ahmdev>`: compile supported language constructs into portable `.ahmbc` bytecode.\n- `ahm bytecode-run <file.ahmbc>`: execute a validated bytecode file in the AHMDev VM.
- Formatter preserves source tokens, comments, blank lines and string contents; only leading indentation is normalized.
- Project creation refuses to overwrite a non-empty directory.
- All 2.18 language and native-runtime features remain available.

## شروع سریع / Quick start

```bash
python -m pip install -e ".[dev]"
ahm --version
ahm new hello-ahm
cd hello-ahm
ahm run src/main.ahmdev
ahm check src/main.ahmdev
ahm format src/main.ahmdev
ahm format --check src/main.ahmdev
```

## Language example

```ahm
بگذار نام: رشته = "جهان"
تابع خوشامد(شخص: رشته) -> رشته {
    بازگردان "سلام " + شخص
}
چاپ خوشامد(نام)
```

## Architecture

| Component | Responsibility |
|---|---|
| Python 3.10+ | Lexer, parser, interpreter, CLI, project tools and bridges |
| C11 | Checked signed 64-bit arithmetic |
| C++20 | Native expression engine and C ABI |
| Go 1.22 | Optional JSON worker, concurrency and data operations |

## Tests

```bash
python -m pytest -q
cmake -S native -B native/build -DBUILD_TESTING=ON
cmake --build native/build --config Release
ctest --test-dir native/build -C Release --output-on-failure
cd go && go test ./...
```

## Compatibility and honest scope

The 3.0 directory retains the 2.18 implementation and regression suite. The formatter is intentionally conservative: it formats indentation, not expression layout. The static type analyzer checks declared variable types, function argument counts and annotated parameter/return types, while unknown dynamic expressions remain `any`. The project manifest is a starter metadata file; a package registry/resolver is not included. This release does not claim a complete native compiler, JIT, self-hosting compiler, or general-purpose sandbox.

راهنمای ابزارهای توسعه:
- [راهنمای فارسی](docs/TOOLING_FA.md)
- [English tooling guide](docs/TOOLING_EN.md)

License: MIT.
