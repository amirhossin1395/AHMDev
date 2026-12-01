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
