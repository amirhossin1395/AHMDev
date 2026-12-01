#include "ahmdev_c_runtime.h"
#include <limits.h>
#include <stdio.h>
static int failures = 0;
static void check(const char *op, int64_t a, int64_t b, int status_expected, int64_t value_expected) {
    int64_t value = 0;
    int status = ahm_c_integer_binary(op, a, b, &value);
    if (status != status_expected || (status == 0 && value != value_expected)) {
        fprintf(stderr, "failed: %s status=%d value=%lld\n", op, status, (long long)value);
        ++failures;
    }
}
int main(void) {
    size_t length = 0;
    if (ahm_c_validate_expression("2 + 3", 5, &length) != 0 || length != 5) ++failures;
    if (ahm_c_validate_expression("123456", 5, &length) != 2) ++failures;
    if (ahm_c_validate_expression(NULL, 5, &length) != 1) ++failures;
    check("add", 20, 22, 0, 42);
    check("sub", 20, 22, 0, -2);
    check("mul", -7, 6, 0, -42);
    check("div", -42, 6, 0, -7);
    check("mod", -43, 6, 0, -1);
    check("mod", INT64_MIN, -1, 0, 0);
    check("add", INT64_MAX, 1, 3, 0);
    check("sub", INT64_MIN, 1, 3, 0);
    check("mul", INT64_MIN, -1, 3, 0);
    check("div", 1, 0, 2, 0);
    check("mod", 1, 0, 2, 0);
    check("unknown", 1, 2, 1, 0);
    if (failures) return 1;
    puts("AHMDev C runtime tests passed");
    return 0;
}
