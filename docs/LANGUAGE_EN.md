# AHMDev Language Guide 0.2

AHMDev source files use UTF-8 and the exact `.AHMDev` extension. Identifiers may contain Latin or Persian letters. Current keywords are English; strings can contain Persian and English text.

~~~ahm
let name = "World"
let نام = "دنیا"
print "Hello, " + name
print "سلام " + نام
~~~

## Values
Numbers, strings, booleans (`true`, `false`), `null`, and arrays.

## Variables
~~~ahm
let score = 10
score = score + 5
~~~

## Conditions
~~~ahm
if score >= 10 {
    print "passed"
} else {
    print "try again"
}
~~~

## Loops
~~~ahm
let i = 0
while i < 3 {
    print i
    i = i + 1
}
~~~

## Functions
~~~ahm
fn add(a, b) {
    return a + b
}
print add(4, 5)
~~~

## Built-ins
`len`, `str`, `int`, `float`, `type`, `range`, and `input`.

## Operators
Arithmetic: `+`, `-`, `*`, `/`, `%`.
Comparison: `==`, `!=`, `<`, `<=`, `>`, `>=`.
Logic: `and`, `or`, `not`.

## Current scope
The 0.2 interpreter does not yet implement classes, modules, for-loops, exceptions in the language, filesystem/network APIs, GUI, native compilation, or package management. See ROADMAP.md.
