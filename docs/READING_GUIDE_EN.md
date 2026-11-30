# AHMDev English Reading Guide

This guide explains how to read and understand source files written in **AHMDev**. AHMDev supports Persian and English keywords, while source files use the official `.AHMDev` extension.

## 1. Read a source file

AHMDev source code is UTF-8 text. You can open a `.AHMDev` file with any code editor that supports UTF-8, such as Visual Studio Code.

Example:

```ahm
let message = "Hello, AHMDev!"
print message
```

The program declares a variable named `message`, assigns a string to it, and prints the value.

## 2. Persian and English keywords

The language accepts these Persian and English keyword forms:

| English | Persian |
| --- | --- |
| `let` | `بگذار`, `متغیر` |
| `fn` | `تابع` |
| `if` | `اگر` |
| `else` | `وگرنه` |
| `while` | `تاوقتی`, `تا_وقتی` |
| `return` | `بازگردان`, `برگردان` |
| `print` | `چاپ` |
| `true` | `درست` |
| `false` | `نادرست` |
| `null` | `تهی` |
| `and` | `و` |
| `or` | `یا` |
| `not` | `نه` |

Identifiers and string values can be written in Persian or English.

## 3. Variables and output

```ahm
let language = "AHMDev"
let version = 0.2
print language
print version
```

- `let` declares a variable.
- `=` assigns a value.
- `print` writes a value to the output.

## 4. Functions

Use `fn` to define a function and `return` to return a value.

```ahm
fn add(first, second) {
    return first + second
}

let total = add(10, 20)
print total
```

Use the regular English comma `,` between function parameters and arguments.

## 5. Conditions and loops

```ahm
let score = 18

if score >= 10 {
    print "Passed"
} else {
    print "Try again"
}

let counter = 1
while counter <= 3 {
    print counter
    counter = counter + 1
}
```

## 6. Built-in functions

The current interpreter includes these built-in functions:

- `len(value)`: returns the length of a value.
- `str(value)`: converts a value to a string.
- `int(value)`: converts a value to an integer.
- `float(value)`: converts a value to a floating-point number.
- `type(value)`: returns the value's type.
- `range(...)`: creates a range of numbers.
- `input(...)`: reads user input.

## 7. Run a file

From the repository root, install the project in editable mode and run an example:

```bash
python -m pip install -e .
ahm run examples/hello.AHMDev
```

You can also check a file without running it:

```bash
ahm check examples/hello.AHMDev
```

Or start the interactive shell:

```bash
ahm repl
```

## 8. Current implementation scope

This guide describes the current AHMDev 0.2 interpreter. The language is under active development. Features such as classes, modules, exception handling, a native compiler, and a full standard library are not yet part of the current implementation.

For the complete language reference, see [LANGUAGE_EN.md](LANGUAGE_EN.md). For the Persian reference, see [LANGUAGE_FA.md](LANGUAGE_FA.md).
