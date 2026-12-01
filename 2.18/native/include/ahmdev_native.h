#ifndef AHMDEV_NATIVE_H
#define AHMDEV_NATIVE_H

#include <stddef.h>
#include <stdint.h>

#if defined(_WIN32)
#  if defined(ahmdev_native_EXPORTS)
#    define AHMDEV_API __declspec(dllexport)
#  else
#    define AHMDEV_API __declspec(dllimport)
#  endif
#else
#  define AHMDEV_API __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif

/*
 * Evaluate a numeric expression.
 * Returns 0 on success, 1 for invalid arguments, 2 for parse/evaluation errors.
 * No C++ exception crosses this ABI boundary.
 */
AHMDEV_API int ahm_eval_expression(
    const char* expression,
    double* result,
    char* error_buffer,
    size_t error_buffer_size
);

/* C11 signed-64-bit arithmetic. Status: 0 success, 1 invalid, 2 zero divisor, 3 overflow. */
AHMDEV_API int ahm_eval_integer_operation(const char* operation, int64_t left, int64_t right, int64_t* result);

#ifdef __cplusplus
}
#endif

#endif
