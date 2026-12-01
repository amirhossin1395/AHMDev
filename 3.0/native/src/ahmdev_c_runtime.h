#ifndef AHMDEV_C_RUNTIME_H
#define AHMDEV_C_RUNTIME_H
#include <stddef.h>
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
/* Status: 0 success, 1 invalid argument, 2 too long/division by zero, 3 overflow. */
int ahm_c_validate_expression(const char *input, size_t max_length, size_t *length_out);
int ahm_c_integer_binary(const char *operation, int64_t left, int64_t right, int64_t *result);
#ifdef __cplusplus
}
#endif
#endif
