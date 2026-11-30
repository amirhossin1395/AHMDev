# AHMDev | A Persian and English Programming Language

**AHMDev** is an independent, general-purpose programming language project designed to let developers write code using Persian or English keywords, Persian or Latin identifiers, and UTF-8 text.

**AHMDev 0.2.0** includes a working, installable interpreter. This release is the foundation of the language, not a claim that the language is complete or production-ready. See the documentation and roadmap for the current implementation status.

## AHMDev 1.00 development preview

The independent [1.00 development interpreter](1.00/) is now at package version 1.0.1. It adds arrays and dictionaries with indexed access, Persian/English standard-library helpers, expanded collection operations, Persian and English language references, and initial VS Code syntax support. Its 36-test suite passes on Python 3.10 through 3.13. It remains a development build, not a stable release. See [the 1.00 release notes](releases/1.00.md).

## Persian and English in the same language

AHMDev supports both keyword styles:

```ahm
# English
let name = "World"
print "Hello " + name

fn square(number) {
    return number * number
}
print square(7)
```

```ahm
# Persian
بگذار نام = "دنیا"
چاپ "سلام " + نام

تابع مربع(عدد) {
    بازگردان عدد * عدد
}
چاپ مربع(7)
```

Variable and function names can also be written in Persian or English. The official source file extension is **.AHMDev**.

## Current features (0.2)

- Interpreter implemented in Python 3.10+, with no external runtime dependencies
- Persian and English keywords
- Variables, numbers, strings, arrays, and arithmetic/logical operators
- if/else conditions, while loops, functions, and return
- Built-ins: `len`, `str`, `int`, `float`, `type`, `range`, and `input`
- Basic error messages with line and column information
- Execution-step and call-depth limits
- Command-line interface, syntax checking, REPL, and automated tests
- Persian and English documentation

## Version folders and releases

Each project version has its own root-level folder named after the exact version, such as `1.00/` or `1.01/`. The current 1.00 workspace is under development; the active interpreter remains 0.2.0 until the 1.00 acceptance criteria are met.

Release notes are kept under `releases/`. Every official release should also have a matching Git tag and a published GitHub Release after all required tests and CI checks pass. A release-notes file is not itself a published GitHub Release.

## Installation

```bash
git clone https://github.com/amirhossin1395/AHMDev.git
cd AHMDev
python -m pip install -e ".[dev]"
```

## Run AHMDev programs

```bash
ahm run examples/hello.AHMDev
ahm check examples/hello.AHMDev
ahm repl
```

You can also run the interpreter without installing the command-line entry point:

```bash
python -m ahmdev run examples/hello.AHMDev
```

## Run tests

```bash
python -m pytest
```

GitHub Actions runs the test suite against multiple Python versions.

## Project structure

- `src/ahmdev/`: lexer, parser, runtime, and CLI
- `examples/`: sample programs using the .AHMDev extension
- `tests/`: automated tests
- `docs/LANGUAGE_EN.md`: English language reference
- `docs/READING_GUIDE_EN.md`: English reading guide
- `docs/LANGUAGE_FA.md`: Persian language reference
- `docs/ROADMAP.md`: project roadmap
- `docs/TECHNICAL_ARCHITECTURE.md`: overall language and compiler architecture
- `docs/COMPILER_DESIGN.md`: compiler pipeline and backend design
- `docs/SYSTEM_PROGRAMMING.md`: systems and freestanding programming requirements

## Security and current limitations

The current interpreter does not expose direct filesystem, network, or system-command APIs to AHMDev programs by default. Execution-step and function-call-depth limits are provided, but they are not a replacement for an operating-system sandbox. Run untrusted code only in an isolated environment.

## Long-term vision: applications and operating systems

The long-term goal is for AHMDev to support both high-level application development and low-level systems programming, including freestanding programs, kernels, and device drivers. The proposed design uses an LLVM-based native backend initially, a hybrid managed/manual memory model, explicit unsafe boundaries, and first-class Persian and English syntax.

These are development goals, not current 0.2 capabilities. The current release is a Python-based interpreter and cannot compile native executables or operating-system kernels. See the [technical architecture](docs/TECHNICAL_ARCHITECTURE.md), [compiler design](docs/COMPILER_DESIGN.md), [systems programming requirements](docs/SYSTEM_PROGRAMMING.md), and [roadmap](docs/ROADMAP.md).

Integration with AHMDesktopOS and AIO packages may be developed in the future, but those are not part of the current 0.2 runtime.

## Contributing

Open an issue to report a bug or suggest a feature. See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License

MIT. See [LICENSE](LICENSE) for details.

---

# AHMDev | زبان برنامه‌نویسی فارسی و انگلیسی

**AHMDev** یک پروژهٔ زبان برنامه‌نویسی مستقل و چندمنظوره است که برای نوشتن کد با کلیدواژه‌های فارسی یا انگلیسی، شناسه‌های فارسی/لاتین و متن UTF-8 طراحی می‌شود.

**AHMDev 0.2.0** یک مفسر اجرایی و قابل نصب دارد. این نسخه پایهٔ توسعه است، نه ادعای یک زبان کامل و نهایی. وضعیت هر قابلیت در مستندات و نقشهٔ راه مشخص شده است.

## 🌍 فارسی و English، هر دو زبان

هر دو سبک زیر در یک پروژه قابل استفاده‌اند:

```ahm
# کلیدواژه‌های فارسی
بگذار نام = "دنیا"
چاپ "سلام " + نام

تابع مربع(عدد) {
    بازگردان عدد * عدد
}
چاپ مربع(7)
```

```ahm
# English keywords
let name = "World"
print "Hello " + name

fn square(number) {
    return number * number
}
print square(7)
```

می‌توان نام متغیر و تابع را هم فارسی یا انگلیسی انتخاب کرد. پسوند رسمی فایل منبع دقیقاً **.AHMDev** است.

## امکانات فعلی 0.2

- مفسر مستقل با Python 3.10+ و بدون وابستگی runtime خارجی
- کلیدواژه‌های فارسی و انگلیسی
- متغیرها، اعداد، رشته‌ها، آرایه‌ها و عملگرهای حسابی/منطقی
- شرط if/else، حلقه while و توابع با return
- توابع داخلی: `len`, `str`, `int`, `float`, `type`, `range`, `input`
- پیام خطای پایه با شمارهٔ خط و ستون
- محدودیت تعداد گام‌های اجرا و عمق فراخوانی
- CLI، بررسی نحوی، REPL و تست خودکار
- راهنمای فارسی و انگلیسی

## پوشه‌بندی نسخه‌ها و انتشارها

هر نسخه پوشه‌ای مستقل در ریشهٔ مخزن دارد که نام آن دقیقاً شمارهٔ همان نسخه است؛ مانند `1.00/` یا `1.01/`. فضای کاری 1.00 فعلاً در حال توسعه است و مفسر اجرایی فعال تا زمان گذراندن معیارهای پذیرش 1.00 همچنان 0.2.0 باقی می‌ماند.

یادداشت انتشار هر نسخه در پوشهٔ `releases/` نگهداری می‌شود. هر انتشار رسمی باید پس از موفقیت تست‌ها و CI، یک Git tag و یک GitHub Release متناظر هم داشته باشد. فایل یادداشت انتشار به‌تنهایی انتشار رسمی GitHub نیست.

## نصب

```bash
git clone https://github.com/amirhossin1395/AHMDev.git
cd AHMDev
python -m pip install -e ".[dev]"
```

## اجرا

```bash
ahm run examples/hello.AHMDev
ahm check examples/hello.AHMDev
ahm repl
```

بدون نصب بسته:

```bash
python -m ahmdev run examples/hello.AHMDev
```

## اجرای تست‌ها

```bash
python -m pytest
```

GitHub Actions تست‌ها را روی چند نسخهٔ Python اجرا می‌کند.

## ساختار پروژه

- `src/ahmdev/`: lexer، parser، runtime و CLI
- `examples/`: برنامه‌های نمونه با پسوند .AHMDev
- `tests/`: تست‌های خودکار
- `docs/LANGUAGE_FA.md`: مرجع فارسی
- `docs/LANGUAGE_EN.md`: مرجع زبان انگلیسی
- `docs/READING_GUIDE_EN.md`: راهنمای خواندن انگلیسی
- `docs/ROADMAP.md`: نقشهٔ راه

## امنیت و محدودیت‌های نسخهٔ فعلی

مفسر فعلی به‌صورت پیش‌فرض API مستقیم برای فایل‌سیستم، شبکه یا اجرای فرمان‌های سیستم در اختیار برنامه نمی‌گذارد. محدودیت گام اجرا و عمق تابع وجود دارد، اما این محدودیت‌ها جایگزین sandbox امنیتی سیستم‌عامل نیستند. کد ناشناس را فقط در محیط ایزوله اجرا کنید.

## هدف بلندمدت

AHMDev برای کاربردهای عمومی از جمله ابزارهای خط فرمان، برنامه‌های دسکتاپ، اتوماسیون، آموزش و توسعهٔ نرم‌افزار طراحی می‌شود. برای رسیدن به این هدف باید کتابخانهٔ استاندارد، ماژول‌ها، مدیریت بسته، APIهای کنترل‌شده، ابزارهای توسعه، کامپایلر و پشتیبانی چندسکویی در نسخه‌های بعدی تکمیل شوند.

ارتباط با AHMDesktopOS و بسته‌های AIO در آینده قابل توسعه است، اما هنوز بخشی از قابلیت اجرایی 0.2 نیست.

## مشارکت

برای گزارش خطا یا پیشنهاد قابلیت Issue بسازید. راهنمای مشارکت: [CONTRIBUTING.md](CONTRIBUTING.md).

## مجوز

MIT. جزئیات در [LICENSE](LICENSE).
