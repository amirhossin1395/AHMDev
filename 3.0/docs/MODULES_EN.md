# Modules in AHMDev 2.18

## 1. Recommended project layout

~~~text
project/
├── main.AHMDev
└── modules/
    ├── math.AHMDev
    └── text.AHMDev
~~~

## 2. Namespaced imports

~~~ahm
import "modules/math.AHMDev" as math
print math.square(5)
~~~

Top-level declarations in a module are available through its namespace. Module-local names are not copied into the caller's global scope.

## 3. Exports and private module scope

~~~ahm
let private_value = 40
fn answer() { return private_value + 2 }
~~~

The function retains its defining environment, so it can access module-local values without leaking them into the importing program.

## 4. Nested imports

A module can import another module using its own namespace:

~~~ahm
import "math.AHMDev" as math
fn quadruple(value) {
    return math.double(math.double(value))
}
~~~

Nested paths are resolved relative to the importing file, but every resolved path must remain inside the original project root.

## 5. Cache and circular imports

- A namespaced module is cached after its first successful load during one top-level file execution.
- Importing the same file under another alias reuses the cached module value.
- Circular imports are detected while a module is loading and rejected.
- A new top-level file execution starts with a fresh module cache.

## 6. Path security

Every resolved import path must remain under the original project directory. Attempts to escape that boundary are rejected, including from nested modules.

## 7. Backward compatibility

Imports without aliases retain the legacy shared-namespace behavior. New projects should prefer namespaced imports.

## 8. Run the module example

From the `2.18` directory:

~~~bash
ahm run examples/modules/main.AHMDev
~~~
