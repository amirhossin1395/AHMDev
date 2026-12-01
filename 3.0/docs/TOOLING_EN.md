# AHMDev 3.0 Developer Tooling

## Create a project

```bash
ahm new my-project
cd my-project
ahm run src/main.ahmdev
```

The command creates `src/main.ahmdev`, `ahmdev.toml`, a README and a gitignore. It refuses to overwrite a non-empty destination directory.

## Format source

```bash
ahm format src/main.ahmdev
ahm fmt src/main.ahmdev
ahm format --check src/main.ahmdev
```

The formatter is intentionally conservative. It normalizes leading indentation based on lexical brace tokens and preserves strings, comments, blank lines and program tokens.

Use `--check` in CI. It never writes the file and exits non-zero when formatting changes would be required.

The default indentation width is four spaces. Configure it with `--indent-width` (1 through 8).

## Validate and run

```bash
ahm check src/main.ahmdev
ahm run src/main.ahmdev
ahm --version
```

Source files use the exact `.ahmdev` extension.
