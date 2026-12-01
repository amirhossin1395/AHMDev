# AHMDev | زبان برنامه‌نویسی فارسی و انگلیسی

<p align="center">
  <strong>یک زبان، دو شیوهٔ نوشتن: فارسی و English</strong><br>
  زبان برنامه‌نویسی مستقل با پسوند رسمی <code>.AHMDev</code>
</p>

<p align="center">
  <a href="https://github.com/amirhossin1395/AHMDev/actions"><img alt="CI" src="https://github.com/amirhossin1395/AHMDev/actions/workflows/ahmdev-300.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-blue.svg"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB">
  <img alt="C11 runtime" src="https://img.shields.io/badge/C-C11-A8B9CC">
  <img alt="C++20 native engine" src="https://img.shields.io/badge/C%2B%2B-C%2B%2B20-00599C">
  <img alt="Go runtime" src="https://img.shields.io/badge/Go-1.22-00ADD8">
  <img alt="Source extension" src="https://img.shields.io/badge/source-.AHMDev-7c3aed">
</p>

AHMDev یک زبان برنامه‌نویسی مستقل و چندمنظوره در حال توسعه است. هدف آن فراهم‌کردن تجربه‌ای یکپارچه برای برنامه‌نویسی با کلیدواژه‌ها و شناسه‌های فارسی یا انگلیسی است. فایل‌های منبع با UTF-8 و پسوند اختصاصی `.AHMDev` نوشته می‌شوند.

> **وضعیت پروژه:** جدیدترین نسخهٔ مستقل زبان **3.0.0** در پوشهٔ `3.0/` قرار دارد. این نسخه بر پایهٔ runtime سازگار 2.18 ساخته شده و ابزار ساخت پروژه (`ahm new`) و قالب‌بندی کد (`ahm format`) را اضافه می‌کند. اجزای C11، C++20 و Go نیز حفظ شده‌اند. نسخه‌های قدیمی‌تر برای مطالعهٔ تاریخچه و سازگاری نگهداری می‌شوند.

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

## 📚 راهنمای خواندن حرفه‌ای پروژه، از اولین نسخه تا جدیدترین مسیر توسعه

اگر برای اولین بار وارد AHMDev شده‌اید، **از بالا به پایین داخل همهٔ فایل‌ها نپرید**. این پروژه چند خط توسعه دارد و هر خط برای هدف متفاوتی ساخته شده است. این راهنما مسیر مطالعه را طوری مرتب می‌کند که از «شناخت زبان» به «درک موتور اجرا»، سپس «معماری Native» و در نهایت «توسعهٔ خود زبان» برسید.

### 🧭 اصل طلایی مطالعه

AHMDev را در چهار لایه بخوانید:

```text
شناخت زبان
   ↓
یادگیری نحو و رفتار
   ↓
شناخت مفسر و کتابخانه استاندارد
   ↓
شناخت Native / C++ / Go و معماری نسخه‌های جدید
```

**ترتیب پیشنهادی:** ابتدا نسخهٔ پایه، سپس 1.00، بعد 1.9.1، 2.14، 2.18 و در پایان 3.0.

---

### 0️⃣ نسخهٔ پایه، نقطهٔ شروع تاریخی

**هدف مطالعه:** فهم ایدهٔ اصلی AHMDev و ساده‌ترین مسیر اجرای یک برنامه.

بخوانید:

1. `README.md` ریشه
2. `src/ahmdev/`
3. `examples/`
4. `tests/`

در این مرحله دنبال این سؤال باشید:

> «یک فایل AHMDev چطور از متن خام به اجرای واقعی می‌رسد؟»

این نسخه برای یادگیری معماری پایه عالی است، اما مرجع قابلیت‌های جدیدتر زبان نیست.

---

### 1️⃣ نسخهٔ 1.00، یادگیری زبان از طریق پیاده‌سازی

**هدف مطالعه:** شناخت نحو، lexer، parser، runtime و APIهای داخلی.

ترتیب پیشنهادی:

| مرحله | فایل / پوشه | چیزی که یاد می‌گیرید |
|---|---|---|
| 1 | `1.00/README.md` | تصویر کلی نسخه |
| 2 | `1.00/docs/LANGUAGE_FA.md` | مرجع کامل فارسی زبان |
| 3 | `1.00/docs/LANGUAGE_EN.md` | Language Reference انگلیسی |
| 4 | `1.00/examples/` | نمونه‌های واقعی |
| 5 | `1.00/src/ahmdev/lexer.py` | تبدیل متن به Token |
| 6 | `1.00/src/ahmdev/parser.py` | ساختار نحوی و AST |
| 7 | `1.00/src/ahmdev/runtime.py` | اجرای برنامه |
| 8 | `1.00/src/ahmdev/stdlib.py` | کتابخانه استاندارد |
| 9 | `1.00/tests/` | قرارداد رفتاری نسخه |

**قانون مهم:** اگر می‌خواهید خود زبان را توسعه دهید، بعد از خواندن مستندات، مستقیماً سراغ تست‌ها بروید. تست‌ها مشخص می‌کنند رفتار مورد انتظار واقعاً چیست.

---

### 1.9️⃣ نسخهٔ 1.9.1، مطالعهٔ زبانِ کامل‌تر

**هدف مطالعه:** فهم مسیر تکامل AHMDev از یک مفسر پایه به یک runtime امن‌تر و غنی‌تر.

این نسخه در شاخهٔ توسعهٔ پروژه قرار دارد و برای مطالعهٔ قابلیت‌های گسترده‌تر شامل:

- حلقه‌های بیشتر و تو در تو
- `elif` / `وگرنه_اگر`
- توان و تقسیم صحیح
- کتابخانه استاندارد گسترده‌تر
- JSON، Base64، Hash، Regex، تاریخ، Path و Random
- محدودیت‌های امنیتی runtime
- stringify مقاوم در برابر چرخه
- تست‌های گسترده‌تر

مطالعهٔ پیشنهادی:

```text
1.9.1/README.md
      ↓
1.9.1/docs/
      ↓
1.9.1/src/ahmdev/
      ↓
1.9.1/tests/
      ↓
1.9.1/examples/
```

**نکته:** 1.9.1 را به‌عنوان ادامهٔ مستقیم مسیر زبان بخوانید، نه یک زبان کاملاً جدا.

---

### 2️⃣ نسخهٔ 2.18، پایهٔ ماژول‌ها و معماری چندزبانه

**هدف مطالعه:** فهم معماری چندلایهٔ AHMDev و اتصال خود زبان به C/C++ و Go.

2.18 پایهٔ سازگاری نسخهٔ 3.0 است: قابلیت‌های runtime چندزبانهٔ 2.14 را حفظ می‌کند و ماژول‌های مستقل، فضای نام‌دار و کنترل امن‌تر مسیر import را اضافه می‌کند.

معماری مفهومی:

```text
                    AHMDev 2.18
                         │
                  Python Interpreter
                         │
          ┌──────────────┼──────────────┐
          │              │              │
        C11           C++20          Go 1.22
   checked int64   native math     parallel worker
          │              │              │
          └──────────────┴──────────────┘
                         │
              AHMDev Program + Modules
```

ترتیب مطالعهٔ 2.18:

1. `2.18/README.md`
2. `2.18/docs/NATIVE_RUNTIME_FA.md`
3. `2.18/docs/STANDARD_LIBRARY_FA.md`
4. `2.18/native/`
5. `2.18/src/ahmdev/native.py`
6. `2.18/tests/`
7. `2.18/examples/`
8. `2.18/native/src/ahmdev_c_runtime.c` و `2.18/native/src/ahmdev_c_runtime.h` برای هستهٔ C11
9. `2.18/native/src/ahmdev_native.cpp` و `2.18/native/include/ahmdev_native.h` برای موتور C++20 و ABI
10. `2.18/go/cmd/ahmgo/` برای runtime و پردازش موازی Go

در کد فعلی 2.18، Python مسئول lexer، parser، مفسر سازگار، کتابخانهٔ استاندارد و orchestration است؛ C11 عملیات صحیح 64 بیتیِ کنترل‌شده و اعتبارسنجی ورودی را انجام می‌دهد؛ C++20 موتور عبارت‌های عددی و ABI را پیاده می‌کند؛ و Go worker مستقل، جمع و map موازی، آمار و مرتب‌سازی را اجرا می‌کند. شبکهٔ عمومی، کامپایل کامل Native و async/await هنوز پیاده‌سازی نشده‌اند.

در 2.18 می‌توانید ماژول‌ها را با `import "module.AHMDev" as module` وارد کنید. اعضای ماژول در فضای نام مستقل قرار می‌گیرند و به global برنامه نشت نمی‌کنند. معادل فارسی این نحو `وارد "module.AHMDev" به_عنوان ماژول` است.

> ⚠️ هر قابلیتی که هنوز در کد، تست و CI پیاده‌سازی نشده باشد، «هدف توسعه» است و نباید قابلیت نهایی 2.18 تلقی شود.

---

### 🔬 اگر می‌خواهید خود زبان را توسعه دهید

مسیر حرفه‌ای Contributor:

```text
README
 ↓
Language Reference
 ↓
Examples
 ↓
Tests
 ↓
Lexer
 ↓
Parser
 ↓
Runtime
 ↓
Standard Library
 ↓
Native Layer
 ↓
C/C++
 ↓
Go
 ↓
CI
```

قبل از هر تغییر زبانی، ابتدا تست مربوط به رفتار موردنظر را پیدا یا اضافه کنید. سپس implementation را تغییر دهید و در پایان کل مجموعهٔ تست‌ها را اجرا کنید.

---

### 🧠 اگر فقط می‌خواهید برنامه‌نویسی با AHMDev را یاد بگیرید

نیازی نیست وارد معماری داخلی شوید:

```text
1. README
  ↓
Quick Start
  ↓
Language Reference
  ↓
Examples
  ↓
Standard Library
  ↓
تمرین و ساخت پروژه
```

**پیشنهاد:** ابتدا با نسخه‌ای که مستندات آن را دنبال می‌کنید کار کنید و قابلیت‌های نسخه‌های توسعه‌ای را با قابلیت‌های نسخهٔ پایه قاطی نکنید.

---

### 🏗️ اگر هدف شما توسعهٔ Compiler / Runtime است

این مسیر را انتخاب کنید:

```text
Lexer
  ↓
Parser
  ↓
AST / Runtime
  ↓
Type System
  ↓
IR
  ↓
Native Backend
  ↓
C/C++ ABI
  ↓
Go Integration
  ↓
Tooling / Debugger / LSP
```

در این مسیر، `tests/` و CI به‌اندازهٔ خود source code مهم هستند.

---

### 📦 اگر دنبال یک قابلیت مشخص هستید

| دنبال چه چیزی هستید؟ | از اینجا شروع کنید |
|---|---|
| نحو فارسی | Language Reference فارسی |
| نحو انگلیسی | Language Reference انگلیسی |
| حلقه‌ها | `1.9.1/docs/` و Examples |
| توابع | Language Reference + Tests |
| کتابخانه استاندارد | `docs/STANDARD_LIBRARY_*.md` |
| اجرای برنامه | `runtime.py` |
| Tokenها | `lexer.py` |
| Parser | `parser.py` |
| Native | `2.18/native/` |
| C/C++ | مستندات Native Runtime و `2.18/native/` |
| Go | مستندات و کد Go در خط توسعه 2.18 |
| تست | `tests/` هر نسخه |
| تغییرات هر نسخه | `CHANGELOG.md` و `releases/` |
| معماری کل پروژه | `docs/ARCHITECTURE.md` و `docs/TECHNICAL_ARCHITECTURE.md` |
| مسیر آینده | `docs/ROADMAP.md` |
| مستندات جامع | GitHub Wiki |

---

### 🏆 مسیر پیشنهادی برای مطالعهٔ کامل

اگر می‌خواهید AHMDev را **واقعاً عمیق** یاد بگیرید، این ترتیب را کامل بروید:

```text
مرحله 1  → README و Quick Start
مرحله 2  → Language Reference
مرحله 3  → Examples
مرحله 4  → Tests
مرحله 5  → Lexer
مرحله 6  → Parser
مرحله 7  → Runtime
مرحله 8  → Standard Library
مرحله 9  → 1.9.1 و تکامل زبان
مرحله 10 → 2.14 و 2.18، Native Runtime و ماژول‌ها
مرحله 11 → C/C++
مرحله 12 → Go
مرحله 13 → CI و Release
مرحله 14 → Wiki و Roadmap
```

در پایان این مسیر، شما فقط syntax زبان را نخوانده‌اید؛ **چرخهٔ کامل طراحی، پیاده‌سازی، تست، تکامل و انتشار AHMDev را دنبال کرده‌اید.**

---

## جدیدترین نسخه: AHMDev 3.0

نسخهٔ 3.0 یک پوشهٔ مستقل و قابل نصب است و قابلیت‌های زبان 2.18 را به ارث می‌برد. علاوه بر آن، ابزارهای پایهٔ توسعه را اضافه می‌کند:

- ساخت پروژهٔ آماده با `ahm new my-project`
- قالب‌بندی تورفتگی کد با `ahm format file.AHMDev` یا `ahm fmt`
- بررسی قالب‌بندی در CI با `ahm format --check file.AHMDev`
- تحلیل ایستای نوع‌ها با `ahm typecheck file.AHMDev`، شامل annotationها و امضای توابع
- دیباگر تعاملی با `ahm debug file.AHMDev`، گام‌به‌گام، breakpoint و مشاهدهٔ متغیرها
- کامپایلر Bytecode و ماشین مجازی با `ahm compile file.AHMDev` و `ahm bytecode-run file.ahmbc`
- مستندات دوزبانه و تست‌های رگرسیون

شروع سریع نسخهٔ جدید:

```bash
cd AHMDev/3.0
python -m pip install -e ".[dev]"
ahm --version
ahm new hello-ahm
ahm typecheck hello-ahm/src/main.AHMDev
ahm debug hello-ahm/src/main.AHMDev
ahm compile hello-ahm/src/main.AHMDev
ahm bytecode-run hello-ahm/src/main.ahmbc
ahm run hello-ahm/src/main.AHMDev
```

راهنما: [3.0/README.md](3.0/README.md) · [ساخت پروژه](3.0/docs/TOOLING_FA.md) · [تحلیل نوع‌ها](3.0/docs/TYPECHECK_FA.md) · [دیباگر](3.0/docs/DEBUGGER_FA.md) · [تغییرات 3.0](3.0/CHANGELOG.md)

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
| `3.0/` | 3.0.0 | جدیدترین نسخهٔ مستقل، قالب‌بند، تحلیل‌گر نوع و دیباگر تعاملی |
| `2.18/` | 2.18.0 | runtime سازگار، ماژول‌های مستقل، C11/C++20 و Go |
| `2.14/` | 2.14.0 | پایهٔ معماری چندزبانه و مدل شی‌گرا |
| `1.9.1/` | 1.9.1 | کتابخانه استاندارد و کنترل‌های runtime گسترده |
| `1.00/` | 1.0.1 | مفسر پایهٔ مستقل |
| `editors/vscode/` | 1.1.0 | افزونهٔ زبان و اجرای فایل در VS Code |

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
