# Classes and Structs in AHMDev 2.14

AHMDev 2.14 completion work adds class and record declarations, constructors, fields, methods, and member access.

```ahm
class Person {
    fn init(name) {
        this.name = name
    }

    fn greet(prefix) {
        return prefix + this.name
    }
}

let person = Person("Amir")
print person.greet("Hello ")
```

The Persian aliases are `کلاس`, `ساختار`, and `این`. A constructor is an ordinary method named `init`, `آغاز`, or `سازنده`. Instance methods are bound to the receiver and access it through `this`.

`struct` currently denotes a named record with reference semantics, not a value-copying aggregate. Inheritance, static methods, static typing, pointer types, and whole-program native compilation are not implemented in this milestone.


## Inheritance

Classes may extend a previously declared class using single inheritance. Parent methods are inherited, and a child method with the same name overrides the parent method. `super` calls and struct inheritance are not supported in this milestone.

## Runtime-checked type annotations

Variables, parameters, and function return values may declare types, for example `let age: number = 12` and `fn add(a: number) -> number { return a }`. These annotations are checked at runtime. They are not a static type checker or compile-time analysis. Supported built-in types include `number`, `int`, `float`, `string`, `boolean`, `array`, `dictionary`, `void`, and `any`, plus previously declared class names.

Variable annotations are also enforced on later assignments in the same scope. Typed parameters retain their declared type during function execution.
