# AHMDev | زبان برنامه‌نویسی فارسی و انگلیسی

<p align="center">
  <strong>یک زبان، دو شیوهٔ نوشتن: فارسی و English</strong><br>
  زبان برنامه‌نویسی مستقل با پسوند رسمی <code>.AHMDev</code>
</p>

<p align="center">
  <a href="https://github.com/amirhossin1395/AHMDev/actions"><img alt="CI" src="https://github.com/amirhossin1395/AHMDev/actions/workflows/ahmdev-100.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-blue.svg"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB">
  <img alt="Source extension" src="https://img.shields.io/badge/source-.AHMDev-7c3aed">
</p>

AHMDev یک زبان برنامه‌نویسی مستقل و چندمنظوره در حال توسعه است. هدف آن فراهم‌کردن تجربه‌ای یکپارچه برای برنامه‌نویسی با کلیدواژه‌ها و شناسه‌های فارسی یا انگلیسی است. فایل‌های منبع با UTF-8 و پسوند اختصاصی `.AHMDev` نوشته می‌شوند.

> **وضعیت پروژه:** نسخهٔ پایهٔ 0.2.0 یک مفسر قابل اجرا دارد. پوشهٔ مستقل `1.00/` خط توسعهٔ جدیدتر است و بستهٔ مفسر آن در حال حاضر 1.0.1 است. این خط هنوز پیش‌انتشار توسعه‌ای است و نباید با کامپایلر Native یا نسخهٔ پایدار 1.0 اشتباه گرفته شود.

## فهرست
- [ویژگی‌های زبان](#ویژگیهای-زبان)
- [نمونه کد](#نمونه-کد)
- [نسخه‌ها و وضعیت پیاده‌سازی](#نسخهها-وضعیت-پیادهسازی)
- [شروع سریع](#شروع-سریع)
- [افزونه Visual Studio Code](#افزونه-visual-studio-code)
- [ساختار مخزن](#ساختار-مخزن)
- [نقشه راه](#نقشه-راه)
- [امنیت و محدودیت‌ها](#امنیت-و-محدودیتها)
- [مشارکت](#مشارکت)
- [English](#english)

## ویژگی‌های زبان

### هویت فارسی و انگلیسی
- کلیدواژه‌های فارسی و انگلیسی در یک زبان واحد
- شناسه‌های فارسی و لاتین
- پشتیبانی متن UTF-8
- پسوند رسمی فایل منبع: `.AHMDev`

### امکانات پیاده‌سازی‌شده در خط توسعه 1.00
- متغیرها، اعداد، رشته‌ها و مقدارهای بولی و تهی
- آرایه‌ها و دیکشنری‌ها، خواندن و تغییر مقدار با اندیس
- اندیس منفی آرایه
- شرط‌های `if/else`
- حلقه‌های `while` و `for/in`
- کنترل حلقه با `break` و `continue`
- تعریف تابع و `return`
- عملگرهای حسابی، مقایسه‌ای و منطقی
- توابع داخلی برای رشته، عدد، آرایه، دیکشنری و بازه
- CLI برای اجرا و REPL
- کنترل تعداد گام اجرا، عمق فراخوانی و اندازه مجموعه‌ها

### نمونهٔ امکانات کتابخانهٔ داخلی 1.00

| انگلیسی | فارسی | کاربرد |
|---|---|---|
| `len` | `طول` | تعداد عناصر |
| `str` | `رشته` | تبدیل به رشته |
| `int` | `عددصحیح` | تبدیل به عدد صحیح |
| `float` | `عدداعشاری` | تبدیل به عدد اعشاری |
| `type` | `نوع` | نوع مقدار |
| `range` | `بازه` | ساخت بازه |
| `input` | `ورودی` | دریافت ورودی |
| `keys` | `کلیدها` | کلیدهای دیکشنری |
| `values` | `مقدارها` | مقدارهای دیکشنری |
| `has` | `دارد` | بررسی وجود کلید |
| `push` | `افزودن` | افزودن به آرایه |
| `sum` | `جمع` | مجموع |
| `min` | `کمینه` | کمترین مقدار |
| `max` | `بیشینه` | بیشترین مقدار |

همچنین `pop`، `remove`، `contains`، `abs`، `round` و `sorted` در دسترس‌اند. جزئیات کامل در [مرجع فارسی زبان](1.00/docs/LANGUAGE_FA.md) آمده است.

## نمونه کد

### فارسی

```ahm
بگذار نام = "جهان"
چاپ "سلام " + نام

تابع مربع(عدد) {
    بازگردان عدد * عدد
}

چاپ مربع(۷)

بگذار نمره‌ها = [۱۸, ۲۰, ۱۵]
چاپ جمع(نمره‌ها)

برای نمره در نمره‌ها {
    چاپ نمره
}
```

### English

```ahm
let name = "World"
print "Hello " + name

fn square(number) {
    return number * number
}

print square(7)

let scores = [18, 20, 15]
print sum(scores)

for score in scores {
    print score
}
```

### آرایه و دیکشنری در 1.00

```ahm
let person = {"name": "Ada", "active": true}
person["score"] = 100

print person["name"]
print has(person, "score")
print keys(person)
```

نمونه‌های بیشتر در پوشهٔ [1.00/examples](1.00/examples/) قرار دارند.

## نسخه‌ها و وضعیت پیاده‌سازی

| مسیر | وضعیت | توضیح |
|---|---|---|
| ریشهٔ مخزن | 0.2.0 | مفسر پایه و قابل نصب |
| `1.00/` | 1.0.1 توسعه‌ای | مفسر مستقل با آرایه، دیکشنری و امکانات بیشتر |
| `editors/vscode/` | 1.0.2 توسعه‌ای | افزونهٔ زبان برای VS Code |

تست‌های خط توسعهٔ 1.00 روی Python 3.10، 3.11، 3.12 و 3.13 اجرا می‌شوند. هر نسخه پوشهٔ مستقل خود را در ریشه دارد و یادداشت‌های انتشار در `releases/` نگهداری می‌شوند.

- [کد نسخه 1.00](1.00/)
- [تغییرات 1.00](1.00/CHANGELOG.md)
- [یادداشت انتشار 1.00](releases/1.00.md)
- [نقشهٔ راه](docs/ROADMAP.md)

**توجه:** نسخهٔ 1.00 هنوز پیش‌انتشار توسعه‌ای است. کامپایلر Native، LLVM، سیستم نوع ایستا، کلاس‌ها، import، خودمیزبانی و هدف‌های کرنل/درایور هنوز تکمیل نشده‌اند.

## شروع سریع

### نیازمندی‌ها
- Python 3.10 یا جدیدتر
- pip
- Git برای دریافت مخزن

### اجرای نسخهٔ پایهٔ ریشه

در پوشهٔ اصلی مخزن:

```bash
git clone https://github.com/amirhossin1395/AHMDev.git
cd AHMDev
python -m pip install -e ".[dev]"
ahm --help
ahm run examples/hello.AHMDev
ahm check examples/hello.AHMDev
ahm repl
python -m pytest
```

### اجرای نسخهٔ توسعه‌ای 1.00

```bash
cd AHMDev/1.00
python -m pip install -e ".[dev]"
ahm --version
ahm run examples/loops.AHMDev
ahm run examples/collections.AHMDev
python -m pytest
```

اگر از قبل داخل پوشهٔ مخزن هستید، فقط دستورهای بعد از `cd AHMDev/1.00` را اجرا کنید.

### اجرای بدون نصب CLI

از ریشهٔ مخزن:

```bash
python -m ahmdev run examples/hello.AHMDev
```

برای اجرای خط توسعهٔ 1.00 بدون نصب CLI، ابتدا وارد پوشهٔ `1.00` شوید و سپس اجرا کنید:

```bash
python -m ahmdev run examples/collections.AHMDev
```

## افزونهٔ Visual Studio Code

پوشهٔ `editors/vscode/` شامل افزونهٔ AHMDev برای شناسایی فایل‌های `.AHMDev`، رنگ‌آمیزی نحوی کلیدواژه‌های فارسی و انگلیسی، رشته‌ها، اعداد، عملگرها و توضیحات، جفت‌سازی براکت‌ها و قطعه‌کدهای آماده است.

- [کد افزونه و راهنمای نصب](editors/vscode/README.md)
- [تغییرات افزونه](editors/vscode/CHANGELOG.md)

**وضعیت انتشار Marketplace:** بسته‌بندی و گردش‌کار انتشار خودکار در مخزن آماده‌سازی شده است؛ اما نمایش در Visual Studio Marketplace منوط به ثبت ناشر و فعال‌سازی Trusted Publishing در حساب Marketplace است. تا زمان تأیید انتشار، افزونه را از سورس مخزن نصب کنید یا فایل VSIX ساخته‌شده در GitHub Actions را دریافت کنید.

## ساختار مخزن

```text
AHMDev/
├── src/ahmdev/              # مفسر پایه 0.2.0
├── examples/                # نمونه‌های نسخهٔ پایه
├── tests/                   # تست‌های نسخهٔ پایه
├── docs/                    # معماری، طراحی کامپایلر و نقشهٔ راه
├── 1.00/                    # خط توسعهٔ مستقل 1.00
│   ├── src/ahmdev/          # lexer، parser، runtime و CLI
│   ├── tests/               # تست‌های نسخهٔ 1.00
│   ├── examples/            # نمونه برنامه‌ها
│   └── docs/                # مرجع فارسی و انگلیسی
├── editors/vscode/          # افزونهٔ VS Code
├── releases/                # یادداشت‌های انتشار
└── .github/workflows/       # CI و بسته‌بندی افزونه
```

## نقشه راه

1. تکمیل و تثبیت معناشناسی هستهٔ زبان
2. نوع‌های ایستا، تحلیل معنایی و پیام خطای دقیق‌تر
3. کلاس‌ها، ساختارها و ماژول‌ها
4. کتابخانهٔ استاندارد و مدیریت بسته
5. ابزارهای توسعه، formatter، debugger و LSP
6. IR تایپ‌شده و نمونهٔ اولیهٔ backend مبتنی بر LLVM
7. کامپایل Native و تعامل با C
8. برنامه‌نویسی سیستمی، مدیریت حافظه و حالت freestanding
9. خودمیزبانی و در آینده پشتیبانی از کرنل و درایور

این موارد هدف‌های توسعه‌اند و نباید به‌عنوان قابلیت فعلی معرفی شوند.

## امنیت و محدودیت‌ها

مفسر فعلی محیط اجرای امن و ایزولهٔ سیستم‌عامل محسوب نمی‌شود. محدودیت گام اجرا، عمق فراخوانی و اندازهٔ مجموعه‌ها برای کنترل خطاهای رایج هستند و جایگزین sandbox نیستند. برنامه‌های ناشناس را فقط در محیط ایزوله اجرا کنید.

## مشارکت

از گزارش باگ، پیشنهاد قابلیت، بهبود مستندات و مشارکت در کد استقبال می‌شود. لطفاً پیش از ارسال تغییرات:
1. مسئله یا پیشنهاد را در Issues بررسی کنید.
2. تغییر را در شاخه‌ای جداگانه انجام دهید.
3. تست‌های مربوط را اجرا کنید.
4. توضیح روشن و نمونهٔ قابل بازتولید در Pull Request بنویسید.

## مجوز

این پروژه تحت مجوز MIT منتشر می‌شود. متن کامل در فایل [LICENSE](LICENSE) قرار دارد.

---

# English

AHMDev is an independent general-purpose programming language project with bilingual Persian and English syntax, UTF-8 identifiers and text, and the dedicated `.AHMDev` source extension.

## Current status
- **Root interpreter:** version 0.2.0, implemented in Python 3.10+.
- **1.00 development line:** package version 1.0.1, with arrays, dictionaries, indexed access, loops, functions, built-ins and Persian aliases. This is a development preview, not a stable native compiler.
- **VS Code extension:** language support is maintained in `editors/vscode/`.

## Quick start

```bash
git clone https://github.com/amirhossin1395/AHMDev.git
cd AHMDev
python -m pip install -e ".[dev]"
ahm --help
ahm run examples/hello.AHMDev
python -m pytest
```

To use the 1.00 development interpreter:

```bash
cd 1.00
python -m pip install -e ".[dev]"
ahm --version
ahm run examples/collections.AHMDev
python -m pytest
```

## Project links
- [Persian language reference](1.00/docs/LANGUAGE_FA.md)
- [English language reference](1.00/docs/LANGUAGE_EN.md)
- [Roadmap](docs/ROADMAP.md)
- [Technical architecture](docs/TECHNICAL_ARCHITECTURE.md)
- [Compiler design](docs/COMPILER_DESIGN.md)
- [Systems programming plan](docs/SYSTEM_PROGRAMMING.md)
- [VS Code extension](editors/vscode/README.md)
- [Release notes](releases/)

Native compilation, LLVM, static typing, modules, self-hosting, FFI, and kernel/driver targets are future development goals, not current features.

Contributions are welcome through GitHub Issues and Pull Requests. AHMDev is licensed under MIT.


## مستندات و ویکی | Wiki

- [ورود به GitHub Wiki](https://github.com/amirhossin1395/AHMDev/wiki)
- [منبع صفحات ویکی در مخزن](wiki/)
- [راهنمای راه‌اندازی انتشار خودکار ویکی](wiki/Publishing.md)

The repository Wiki is the long-form documentation hub. Its source pages live in `wiki/` and are synchronized on each published GitHub Release after the one-time Wiki and `WIKI_TOKEN` setup.
