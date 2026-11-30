# AHMDev 1.00 language reference

This document describes the interpreter features currently implemented in the 1.00 development line.

## Source files and encoding

- File extension: `.AHMDev` (case-sensitive in the current CLI).
- Encoding: UTF-8.
- Comments begin with `#` and continue to the end of the line.
- Keywords and identifiers may be Persian or English.

## Variables and values

```ahm
let count = 12
let title = "AHMDev"
let enabled = true
let nothing = null
```

Persian aliases include `بگذار` and `متغیر`.

Value types: number, string, boolean, null, array, dictionary, function, and native callable.

## Arrays

```ahm
let values = [10, 20, 30]
print values[0]
print values[-1]
values[1] = 25
push(values, 40)
print pop(values)
```

Array indices are zero-based. Negative indices count from the end. Indexed writes are supported. Arrays are mutable.

## Dictionaries

```ahm
let user = {"name": "Amir", "active": true}
print user["name"]
user["score"] = 100
print has(user, "score")
print keys(user)
print values(user)
```

Dictionary keys must be hashable. Duplicate keys in a literal are rejected. Iterating over a dictionary visits its keys.

## Conditions and loops

```ahm
if count >= 10 {
    print "large"
} else {
    print "small"
}

let i = 0
while i < 3 {
    print i
    i = i + 1
}

for value in values {
    print value
}
```

Use `break` to exit the nearest loop and `continue` to skip to the next iteration.

## Functions

```ahm
fn square(number) {
    return number * number
}
print square(8)
```

## Operators

Arithmetic: `+`, `-`, `*`, `/`, `%`.

Comparison: `==`, `!=`, `<`, `<=`, `>`, `>=`.

Logical: `and`, `or`, `not`.

## Built-in functions

| Function | Purpose |
|---|---|
| `len(x)` | Number of elements |
| `str(x)` | Convert to string |
| `int(x)`, `float(x)` | Numeric conversion |
| `type(x)` | Runtime type name |
| `range(...)` | Bounded integer sequence |
| `input(prompt)` | Read a line from standard input |
| `keys(d)`, `values(d)` | Dictionary keys and values |
| `has(d, key)` | Test whether a dictionary has a key |
| `push(a, x)`, `append(a, x)` | Append to an array |
| `pop(a[, index])` | Remove and return an array element |
| `remove(a, x)` | Remove the first matching array value |
| `contains(c, x)` | Membership test |
| `sum(x)`, `min(x)`, `max(x)` | Numeric/ordering helpers |
| `abs(x)`, `round(x)`, `sorted(x)` | Numeric and sorting helpers |

Common Persian aliases are also available: `طول`, `رشته`, `عددصحیح`, `عدداعشاری`, `نوع`, `بازه`, `ورودی`, `کلیدها`, `مقدارها`, `دارد`, `افزودن`, `حذف_آخر`, `حذف`, `جمع`, `کمینه`, `بیشینه`, and `قدر_مطلق`.

## Execution limits

The default interpreter limits execution to 100,000 AST steps, 100 nested function calls, and 100,000 elements per collection or loop. These are guardrails, not a secure operating-system sandbox.

## Not implemented yet

Static type declarations, classes/structs, exceptions in the language, module imports, package manager, async/concurrency, native compiler, LLVM backend, manual memory management, FFI, self-hosting, and freestanding/kernel/driver targets remain roadmap work.
