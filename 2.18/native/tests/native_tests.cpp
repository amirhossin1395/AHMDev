#include "ahmdev_native.h"

#include <cmath>
#include <cstring>
#include <iostream>
#include <string>

namespace {
int failures = 0;

void expect_value(const char* expression, double expected) {
    double actual = 0.0;
    char error[256]{};
    const int status = ahm_eval_expression(expression, &actual, error, sizeof(error));
    if (status != 0 || std::abs(actual - expected) > 1e-10) {
        std::cerr << "FAIL: " << expression << " status=" << status
                  << " actual=" << actual << " error=" << error << '\n';
        ++failures;
    }
}

void expect_error(const char* expression) {
    double actual = 0.0;
    char error[256]{};
    if (ahm_eval_expression(expression, &actual, error, sizeof(error)) == 0) {
        std::cerr << "FAIL: expected error for " << expression << '\n';
        ++failures;
    }
}
}

int main() {
    expect_value("1 + 2 * 3", 7);
    expect_value("(1 + 2) * 3", 9);
    expect_value("2 ** 3 ** 2", 512);
    expect_value("-2 ** 2", -4);
    expect_value("sqrt(81) + abs(-3)", 12);
    expect_value("max(2, 9, 4) + min(3, 5)", 12);
    expect_value("pow(2, 8) / 4", 64);
    expect_value("pi * 2", 6.283185307179586);
    expect_error("1 / 0");
    expect_error("sqrt(-1)");
    expect_error("unknown(2)");
    expect_error("1 +");
    expect_error("1 @ 2");
    expect_error("1e9999");
    double value = 0.0;
    char error[64]{};
    if (ahm_eval_expression(nullptr, &value, error, sizeof(error)) == 0) ++failures;
    if (failures) return 1;
    std::cout << "AHMDev native tests passed\n";
    return 0;
}
