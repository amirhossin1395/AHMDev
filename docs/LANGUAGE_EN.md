# AHMDev Language Guide 0.2

AHMDev source uses UTF-8. Identifiers may be Persian or Latin. Both Persian and English keyword aliases are supported and can be mixed in one source file.

| Concept | English | Persian |
|---|---|---|
| Variable | `let` | `بگذار`, `متغیر` |
| Function | `fn` | `تابع` |
| Conditional | `if` | `اگر` |
| Else branch | `else` | `وگرنه` |
| While loop | `while` | `تاوقتی`, `تا_وقتی` |
| Return | `return` | `بازگردان`, `برگردان` |
| Output | `print` | `چاپ` |
| Boolean | `true/false` | `درست/نادرست` |
| Null | `null` | `تهی` |
| Logic | `and/or/not` | `و/یا/نه` |

~~~ahm
let name = "World"
بگذار نام = "دنیا"
print "Hello " + name
چاپ "سلام " + نام

fn add(a, b) {
    return a + b
}
تابع جمع(a, b) {
    بازگردان a + b
}
~~~

Current values: numbers, strings, booleans, null, and arrays. Built-ins: `len`, `str`, `int`, `float`, `type`, `range`, and `input`.

The exact source file extension is `.AHMDev`. Classes, modules, for-loops, language-level exceptions, filesystem/network APIs, GUI, and native compilation are not implemented in 0.2.
