# Namespaced module example

Run from the `2.18` directory:

~~~bash
ahm run examples/modules/main.AHMDev
~~~

Expected output:

~~~text
25
20
42
~~~

The example demonstrates:
- A module imported with an alias.
- A nested module import resolved relative to its importing module.
- A function retaining access to its module's private scope.
