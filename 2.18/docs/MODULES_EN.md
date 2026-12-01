# Modules in AHMDev 2.18

## Namespaced import

~~~ahm
import "mathlib.AHMDev" as mathlib
print mathlib.square(5)
~~~

Top-level names declared by a module are available through its namespace and are not copied into the caller's global scope.

## Cache and cycles
Namespaced modules are cached after their first successful load during a top-level file execution. Circular imports are rejected while a module is being loaded.

## Path security
Relative paths are resolved from the importing file, but every resolved module must remain under the original project root. This restriction also applies to nested imports.

## Backward compatibility
Imports without an alias keep the legacy shared-namespace behavior. New projects should prefer namespaced imports.