#ifndef AHMDEV_NATIVE_H
#define AHMDEV_NATIVE_H

#include <stddef.h>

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

#ifdef __cplusplus
}
#endif

#endif
