# Changelog

## 1.9.1 (development)

- Established a separate compatibility-first version line from the 1.00 interpreter.
- Retained all existing language syntax and built-ins.
- Carried forward the 1.00 language tests as regression tests.
- Added math, statistics, string, collection, JSON, encoding, hashing, regex, date, path, and random helpers.
- Added Persian aliases for common standard-library functions.
- Documented supported loops and explicit security boundaries.
- Unimplemented features are not represented as available.


## تکمیل‌های شاخهٔ 1.9.1

- افزودن زنجیره‌های شرطی `elif` و `else if` با حفظ `if/else` قبلی
- افزودن توان `**` با تقدم و راست‌همبندی استاندارد، تقسیم صحیح `//` و عضویت `in`
- افزودن عملگر یکانی `+`
- محدودیت اندازه برای منبع، رشته‌ها، مجموعه‌ها و اعداد صحیح و جلوگیری از تخصیص‌های انفجاری
- امن‌سازی تبدیل مجموعه‌های چرخه‌ای به رشته
- محدودکردن اندازهٔ ورودی و خروجی توابع ورودی و JSON
- اجرای CI برای آزمون‌های رگرسیون و قابلیت‌های افزوده‌شده
