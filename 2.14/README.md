# AHMDev 2.14

**وضعیت: نسخهٔ توسعهٔ چندزبانه، در حال اعتبارسنجی.** نسخهٔ 2.14 چهار لایهٔ اجرایی دارد. Python برای سازگاری و orchestration زبان، C برای عملیات عددی سطح پایین و اعتبارسنجی ورودی، C++20 برای موتور عبارت‌های عددی، و Go برای پردازش موازی و عملیات runtime استفاده می‌شود.

## تقسیم مسئولیت زبان‌ها

| زبان | نقش واقعی در 2.14 | مسیر |
|---|---|---|
| Python | lexer، parser، مفسر سازگار 1.9.1، کتابخانهٔ استاندارد، CLI و اتصال لایه‌ها | `src/ahmdev/` |
| C11 | عملیات صحیح signed 64-bit با کنترل سرریز، تقسیم بر صفر و اعتبارسنجی طول ورودی | `native/src/ahmdev_c_runtime.c` |
| C++20 | parser و evaluator عبارت‌های عددی، توابع ریاضی، رابط ABI و اتصال به هستهٔ C | `native/src/ahmdev_native.cpp` |
| Go 1.22 | worker مستقل JSON، جمع موازی، map موازی، آمار و مرتب‌سازی | `go/cmd/ahmgo/main.go` |

این تقسیم‌بندی بر اساس مسئولیت واقعی کد است، نه درصدسازی یا تغییر برچسب‌های GitHub. درصد Languages در GitHub بر اساس حجم فایل‌های قابل‌شناسایی محاسبه می‌شود؛ بنابراین با رشد واقعی هر لایه تغییر می‌کند و الزاماً برابر با سهم مسئولیت معماری نیست.

## قابلیت‌های اجرایی

- سازگاری زبان و فایل‌های `.AHMDev` با مفسر 1.9.1
- کلاس، struct، سازنده، متد، ارث‌بری تک‌پایه و نوع‌دهی بررسی‌شونده در زمان اجرا
- مدیریت خطا با `try/catch/finally/throw` و import محدود به پوشهٔ برنامه
- موتور عبارت عددی C++20 با `sqrt`, `abs`, `min`, `max`, `pow`
- عملیات صحیح C11: `add`, `sub`, `mul`, `div`, `mod` با کنترل overflow
- runtime در Go: `sum`, `parallel_sum`, `parallel_map_square`, `stats`, `sort_numbers`, `sha256`, `parse_int`
- پل‌های محدود و صریح Python به C/C++ و Go؛ بدون اجرای shell یا کد دلخواه از ورودی کاربر

## نصب و اجرای مفسر سازگار

```bash
python -m pip install -e ".[dev]"
ahm --version
ahm run examples/all_features.AHMDev
python -m pytest -q
```

## ساخت هستهٔ C و C++

نیازمند CMake 3.20+، کامپایلر C11 و C++20:

```bash
cmake -S native -B native/build -DCMAKE_BUILD_TYPE=Release
cmake --build native/build --config Release
ctest --test-dir native/build -C Release --output-on-failure
```

```bash
ahm native-info
ahm native-eval "2 ** 8 + sqrt(81)"
ahm native-int add 922 80
```

هستهٔ C از طریق C++ به کتابخانهٔ مشترک متصل است. تابع‌های عمومی در `native/include/ahmdev_native.h` تعریف شده‌اند. هیچ استثنای C++ از مرز ABI عبور نمی‌کند.

## ساخت runtime در Go

```bash
cd go
go test ./...
go build -o ahmgo ./cmd/ahmgo
```

برای اتصال Python، مسیر باینری را در متغیر `AHMDEV_GO_BINARY` قرار بده. در فایل‌های AHMDev می‌توان از built-in محدود `go(...)` و `گو(...)` برای عملیات فهرست‌شده استفاده کرد.

## محدودیت‌های صریح

این نسخه هنوز compiler کامل AHMDev به machine code، JIT، مدیریت بسته، اشاره‌گرهای سطح زبان، sandbox عمومی فایل/شبکه، async/await زبان و self-hosting ندارد. هستهٔ C/C++ و Go مکمل runtime هستند و جایگزین کامل مفسر نشده‌اند. این موارد به‌عنوان قابلیت آماده معرفی نمی‌شوند.

## آزمون‌ها

CI شامل ماتریس Python 3.10 تا 3.13، ساخت و تست C11/C++20 در Linux/macOS/Windows، آزمون پل Python به کتابخانهٔ native و build/test runtime در Go است.

مجوز: MIT.
