#include "ahmdev_native.h"
#include "ahmdev_c_runtime.h"

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <limits>
#include <stdexcept>
#include <string>
#include <string_view>
#include <utility>
#include <vector>

namespace {
constexpr std::size_t kMaxExpressionLength = 4096;
constexpr unsigned kMaxDepth = 128;

class ExpressionParser {
public:
    explicit ExpressionParser(std::string_view input) : input_(input) {
        if (input_.size() > kMaxExpressionLength) {
            throw std::runtime_error("عبارت بیش از 4096 بایت است");
        }
        next();
    }

    double parse() {
        const double value = expression(1);
        if (kind_ != Kind::End) fail("نویسهٔ اضافی پس از عبارت");
        return finite(value);
    }

private:
    enum class Kind { End, Number, Identifier, Plus, Minus, Star, Slash, Percent,
                      Power, LeftParen, RightParen, Comma };

    std::string_view input_;
    std::size_t pos_ = 0;
    unsigned depth_ = 0;
    Kind kind_ = Kind::End;
    double number_ = 0.0;
    std::string identifier_;

    [[noreturn]] void fail(const char* message) const {
        throw std::runtime_error(message);
    }

    static double finite(double value) {
        if (!std::isfinite(value)) throw std::runtime_error("نتیجه عدد متناهی نیست");
        return value;
    }

    void next() {
        while (pos_ < input_.size() && (input_[pos_] == ' ' || input_[pos_] == '\t' ||
               input_[pos_] == '\r' || input_[pos_] == '\n')) ++pos_;
        if (pos_ == input_.size()) { kind_ = Kind::End; return; }
        const char c = input_[pos_];
        if ((c >= '0' && c <= '9') || c == '.') {
            const std::string tail(input_.substr(pos_));
            char* end = nullptr;
            number_ = std::strtod(tail.c_str(), &end);
            if (end == tail.c_str()) fail("عدد نامعتبر است");
            pos_ += static_cast<std::size_t>(end - tail.c_str());
            kind_ = Kind::Number;
            return;
        }
        if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || c == '_') {
            const auto start = pos_++;
            while (pos_ < input_.size()) {
                const char x = input_[pos_];
                if ((x >= 'a' && x <= 'z') || (x >= 'A' && x <= 'Z') ||
                    (x >= '0' && x <= '9') || x == '_') ++pos_;
                else break;
            }
            identifier_ = std::string(input_.substr(start, pos_ - start));
            kind_ = Kind::Identifier;
            return;
        }
        ++pos_;
        switch (c) {
            case '+': kind_ = Kind::Plus; return;
            case '-': kind_ = Kind::Minus; return;
            case '*':
                if (pos_ < input_.size() && input_[pos_] == '*') { ++pos_; kind_ = Kind::Power; }
                else kind_ = Kind::Star;
                return;
            case '/': kind_ = Kind::Slash; return;
            case '%': kind_ = Kind::Percent; return;
            case '(': kind_ = Kind::LeftParen; return;
            case ')': kind_ = Kind::RightParen; return;
            case ',': kind_ = Kind::Comma; return;
            default: fail("نویسهٔ غیرمجاز در عبارت عددی");
        }
    }

    double expression(unsigned min_precedence) {
        if (++depth_ > kMaxDepth) fail("عمق عبارت بیش از حد مجاز است");
        double left = prefix();
        for (;;) {
            const unsigned precedence = current_precedence();
            if (precedence < min_precedence) break;
            const Kind op = kind_;
            next();
            const unsigned next_min = precedence + (op == Kind::Power ? 0U : 1U);
            const double right = expression(next_min);
            switch (op) {
                case Kind::Plus: left = finite(left + right); break;
                case Kind::Minus: left = finite(left - right); break;
                case Kind::Star: left = finite(left * right); break;
                case Kind::Slash:
                    if (right == 0.0) fail("تقسیم بر صفر مجاز نیست");
                    left = finite(left / right); break;
                case Kind::Percent:
                    if (right == 0.0) fail("باقی‌مانده بر صفر مجاز نیست");
                    left = finite(std::fmod(left, right)); break;
                case Kind::Power: left = finite(std::pow(left, right)); break;
                default: fail("عملگر نامعتبر است");
            }
        }
        --depth_;
        return left;
    }

    unsigned current_precedence() const {
        switch (kind_) {
            case Kind::Plus: case Kind::Minus: return 10;
            case Kind::Star: case Kind::Slash: case Kind::Percent: return 20;
            case Kind::Power: return 30;
            default: return 0;
        }
    }

    double prefix() {
        if (kind_ == Kind::Plus) { next(); return prefix(); }
        if (kind_ == Kind::Minus) { next(); return finite(-expression(25)); }
        if (kind_ == Kind::Number) {
            const double value = number_;
            next();
            return finite(value);
        }
        if (kind_ == Kind::LeftParen) {
            next();
            const double value = expression(1);
            if (kind_ != Kind::RightParen) fail("پرانتز بسته نشده است");
            next();
            return value;
        }
        if (kind_ == Kind::Identifier) return identifier_or_call();
        fail("ابتدای عبارت معتبر نیست");
    }

    double identifier_or_call() {
        const std::string name = identifier_;
        next();
        if (kind_ != Kind::LeftParen) {
            if (name == "pi") return 3.14159265358979323846;
            if (name == "e") return 2.71828182845904523536;
            fail("نام عددی ناشناخته است");
        }
        next();
        std::vector<double> args;
        if (kind_ != Kind::RightParen) {
            args.push_back(expression(1));
            while (kind_ == Kind::Comma) { next(); args.push_back(expression(1)); }
        }
        if (kind_ != Kind::RightParen) fail("پرانتز تابع بسته نشده است");
        next();
        if (name == "sqrt" && args.size() == 1) {
            if (args[0] < 0) fail("ریشهٔ عدد منفی در اعداد حقیقی تعریف نشده است");
            return finite(std::sqrt(args[0]));
        }
        if (name == "abs" && args.size() == 1) return std::abs(args[0]);
        if (name == "min" && !args.empty()) return *std::min_element(args.begin(), args.end());
        if (name == "max" && !args.empty()) return *std::max_element(args.begin(), args.end());
        if (name == "pow" && args.size() == 2) return finite(std::pow(args[0], args[1]));
        fail("نام تابع یا تعداد آرگومان‌ها پشتیبانی نمی‌شود");
    }
};
} // namespace

extern "C" AHMDEV_API int ahm_eval_expression(
    const char* expression, double* result, char* error_buffer, std::size_t error_buffer_size
) {
    if (error_buffer && error_buffer_size) error_buffer[0] = '\0';
    if (!expression || !result) {
        if (error_buffer && error_buffer_size) {
            std::strncpy(error_buffer, "آرگومان تهی مجاز نیست", error_buffer_size - 1);
            error_buffer[error_buffer_size - 1] = '\0';
        }
        return 1;
    }
    std::size_t expression_length = 0;
    const int validation = ahm_c_validate_expression(expression, kMaxExpressionLength, &expression_length);
    if (validation != 0) {
        if (error_buffer && error_buffer_size) {
            const char* message = validation == 2 ? "عبارت بیش از 4096 بایت است" : "ورودی نامعتبر است";
            std::strncpy(error_buffer, message, error_buffer_size - 1);
            error_buffer[error_buffer_size - 1] = '\0';
        }
        return validation;
    }
    try {
        ExpressionParser parser(std::string_view(expression, expression_length));
        *result = parser.parse();
        return 0;
    } catch (const std::exception& error) {
        if (error_buffer && error_buffer_size) {
            std::strncpy(error_buffer, error.what(), error_buffer_size - 1);
            error_buffer[error_buffer_size - 1] = '\0';
        }
        return 2;
    } catch (...) {
        if (error_buffer && error_buffer_size) {
            std::strncpy(error_buffer, "خطای داخلی ناشناخته", error_buffer_size - 1);
            error_buffer[error_buffer_size - 1] = '\0';
        }
        return 2;
    }
}

extern "C" AHMDEV_API int ahm_eval_integer_operation(
    const char* operation, std::int64_t left, std::int64_t right, std::int64_t* result
) {
    return ahm_c_integer_binary(operation, left, right, result);
}
