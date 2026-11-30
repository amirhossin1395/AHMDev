# AHMDev 1.9.1

**وضعیت: نسخهٔ توسعه‌ای.** این شاخه ادامهٔ سازگار با نسخهٔ 1.00 است و برنامه‌های معتبر قبلی را هدف سازگاری خود قرار می‌دهد.

AHMDev یک زبان برنامه‌نویسی دوزبانهٔ فارسی و انگلیسی است. پسوند رسمی فایل‌ها `.AHMDev` است. به Python 3.10 یا جدیدتر نیاز دارد و وابستگی زمان اجرای خارجی ندارد.

## نصب و آزمون

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## اجرا

```bash
ahm --version
ahm run examples/all_features.AHMDev
ahm check examples/all_features.AHMDev
ahm repl
```

## سازگاری با 1.00

نحو، کلیدواژه‌ها، نام توابع داخلی و رفتار حلقه‌های نسخهٔ 1.00 حفظ شده‌اند. تست‌های زبان نسخهٔ 1.00 به‌عنوان آزمون رگرسیون در این نسخه قرار گرفته‌اند. قابلیت‌های تازه به‌صورت افزایشی اضافه می‌شوند.

## قابلیت‌های پیاده‌سازی‌شده

- شناسه‌ها و کلیدواژه‌های فارسی و انگلیسی
- متغیر، تابع، مقدار بازگشتی، عملگرهای حسابی، مقایسه‌ای و منطقی
- شرط `if/else`
- حلقه‌های `while`، `for`، `do-while`، `repeat` و `loop`، حلقه‌های تو در تو، `break` و `continue`
- آرایه، دیکشنری، اندیس‌گذاری و تغییر عناصر
- محدودیت گام اجرا، عمق فراخوانی و اندازهٔ مجموعه‌ها
- کتابخانهٔ استاندارد گسترده برای ریاضی، آمار، رشته، مجموعه‌ها، JSON، رمزگذاری، هش، عبارت منظم، تاریخ، مسیر و تصادف

## حلقه‌ها

```ahm
برای عدد در بازه(8) {
    اگر عدد == 2 { ادامه }
    اگر عدد == 6 { بشکن }
    چاپ عدد
}

بگذار i = 0
تاوقتی i < 3 {
    چاپ i
    i = i + 1
}
```

پیمایش آرایه، tuple، رشته، بازه و کلیدهای دیکشنری پشتیبانی می‌شود. `break` و `continue` روی نزدیک‌ترین حلقه اثر می‌گذارند.

## کتابخانهٔ استاندارد

- ریاضی: `sqrt`, `pow`, `floor`, `ceil`, `factorial`, `gcd`, `lcm`, `log`, `sin`, `cos`, `tan`, `degrees`, `radians`
- آمار: `mean`, `median`, `stdev`, `variance`
- رشته: `upper`, `lower`, `trim`, `split`, `join`, `replace`, `substring`, `repeat`, `reverse`, `format`
- مجموعه‌ها: `insert`, `extend`, `unique`, `flatten`, `chunks`, `get`, `set`, `delete`, `merge`, `enumerate`, `zip`
- داده: `json_parse`, `json_stringify`, `base64_encode`, `base64_decode`, `url_encode`, `url_decode`
- ابزار: `hash`, `regex_test`, `regex_replace`, `regex_findall`, `now`, `today`, `date_add_days`, `path_join`, `path_name`, `path_extension`, `path_stem`, `random`, `random_int`, `random_choice`

نام‌های فارسی متداول نیز برای بسیاری از این توابع تعریف شده‌اند. مرجع کامل در `docs/STANDARD_LIBRARY_FA.md` و `docs/STANDARD_LIBRARY_EN.md` قرار دارد.

## مرزهای فعلی

این نسخه مفسر است، نه کامپایلر Native. نحو `try/catch`، import و ماژول در سطح زبان، کلاس‌ها، نوع‌دهی ایستا، async و هم‌زمانی، مدیریت بسته، FFI و تولید کد LLVM هنوز پیاده‌سازی نشده‌اند. دسترسی آزاد به فایل‌سیستم، اجرای فرمان سیستم‌عامل و شبکه عمداً در توابع داخلی قرار نگرفته‌اند و برای اضافه‌شدن به طراحی مجوزها و sandbox نیاز دارند.

## مجوز

MIT. متن مجوز در فایل `LICENSE` قرار دارد.
