#include "ahmdev_c_runtime.h"
#include <limits.h>
#include <string.h>

int ahm_c_validate_expression(const char *input, size_t max_length, size_t *length_out) {
    size_t length = 0;
    if (input == NULL || length_out == NULL) return 1;
    while (length <= max_length && input[length] != '\0') ++length;
    if (length > max_length) return 2;
    *length_out = length;
    return 0;
}

int ahm_c_integer_binary(const char *operation, int64_t left, int64_t right, int64_t *result) {
    if (operation == NULL || result == NULL) return 1;
    if (strcmp(operation, "add") == 0) {
        if ((right > 0 && left > INT64_MAX - right) || (right < 0 && left < INT64_MIN - right)) return 3;
        *result = left + right; return 0;
    }
    if (strcmp(operation, "sub") == 0) {
        if ((right < 0 && left > INT64_MAX + right) || (right > 0 && left < INT64_MIN + right)) return 3;
        *result = left - right; return 0;
    }
    if (strcmp(operation, "mul") == 0) {
        if (left > 0) {
            if ((right > 0 && left > INT64_MAX / right) || (right < 0 && right < INT64_MIN / left)) return 3;
        } else if (left < 0) {
            if ((right > 0 && left < INT64_MIN / right) || (right < 0 && left < INT64_MAX / right)) return 3;
        }
        *result = left * right; return 0;
    }
    if (strcmp(operation, "div") == 0) {
        if (right == 0) return 2;
        if (left == INT64_MIN && right == -1) return 3;
        *result = left / right; return 0;
    }
    if (strcmp(operation, "mod") == 0) {
        if (right == 0) return 2;
        if (left == INT64_MIN && right == -1) { *result = 0; return 0; }
        *result = left % right; return 0;
    }
    return 1;
}
