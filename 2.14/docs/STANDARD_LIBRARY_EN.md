# AHMDev 1.9.1 Standard Library

This reference lists the implemented standard-library functions. English names remain the stable API; common operations also have Persian aliases.

## Math and statistics
`sqrt`, `pow`, `floor`, `ceil`, `trunc`, `factorial`, `gcd`, `lcm`, `log`, `log10`, `exp`, `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `degrees`, `radians`, `mean`, `median`, `stdev`, `variance`, `clamp`, and constants `pi`, `e`.

## Strings
`upper`, `lower`, `trim`, `split`, `join`, `replace`, `starts_with`, `ends_with`, `substring`, `repeat`, `title`, `reverse`, `is_digit`, `is_alpha`, `is_alnum`, and `format`.

## Collections
`insert`, `extend`, `index_of`, `count`, `clear`, `unique`, `flatten`, `chunks`, `sort_by_length`, `get`, `set`, `delete`, `merge`, `copy`, `enumerate`, and `zip`.

## Data and utilities
JSON: `json_parse`, `json_stringify`. Encoding: `base64_encode`, `base64_decode`, `url_encode`, `url_decode`. Hashing: `hash`. Regex: `regex_test`, `regex_replace`, `regex_findall`. Date/time: `now`, `today`, `date_add_days`. Paths: `path_join`, `path_name`, `path_extension`, `path_stem`. Random: `random`, `random_int`, `random_choice`.

Do not use the fast general-purpose `hash` function for password storage. Use a password hashing scheme such as Argon2id in an application layer.

## Security boundary
This version does not expose unrestricted filesystem writes, process execution, or network access. Those capabilities require explicit permissions and sandboxing.


## Loop forms in 1.9.1

```ahm
while condition { print "..." }
for item in collection { print item }
do { print "runs at least once" } while condition
repeat 5 { print "repeat" }
loop { if condition { break } }
```

All loop forms support `continue` and `break`. `repeat` accepts a non-negative integer and is bounded by the collection-size limit. The interpreter step budget also limits accidental infinite loops.
