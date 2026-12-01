# Static Type Analysis in AHMDev 3.0

## Usage

```bash
ahm typecheck src/main.AHMDev
ahm types src/main.AHMDev
```

The command checks explicit variable annotations and function signatures before execution. Diagnostics include source line and column. The command exits non-zero when errors are found.

## Built-in types

`number`, `int`, `float`, `string`, `boolean`, `array`, `dictionary`, `void`, and `any`. Persian aliases include `عدد`, `عددصحیح`, `اعشاری`, `رشته`, `بولی`, `آرایه`, `دیکشنری`, `هیچ`, and `هر`.

## Example

```ahm
let age: int = 20
fn twice(value: number) -> number {
    return value * 2
}
print twice(age)
```

## Current boundaries

The analyzer is intentionally conservative. Dynamic expressions and many standard-library results remain `any` to preserve compatibility with unannotated programs. This is not yet a full generic, inter-module, control-flow-sensitive type system. Runtime annotation checks remain enabled.
