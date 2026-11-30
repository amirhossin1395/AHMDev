# کتابخانهٔ استاندارد AHMDev 1.9.1

این مرجع توابع موجود در کتابخانهٔ استاندارد را فهرست می‌کند. API انگلیسی حفظ شده و برای تعدادی از توابع نام فارسی نیز ارائه شده است.

## ریاضی و آمار
`sqrt` / `ریشه`، `pow` / `توان`، `floor` / `کف`، `ceil` / `سقف`، `trunc`، `factorial`، `gcd`، `lcm`، `log`، `log10`، `exp`، `sin`، `cos`، `tan`، `asin`، `acos`، `atan`، `degrees`، `radians`، `mean` / `میانگین`، `median` / `میانه`، `stdev`، `variance`، `clamp` / `محدودکردن`، ثابت‌های `pi` و `e`.

## رشته
`upper` / `بزرگ`، `lower` / `کوچک`، `trim` / `پاکسازی`، `split` / `تقسیم`، `join` / `اتصال`، `replace` / `جایگزینی`، `starts_with`، `ends_with`، `substring`، `repeat`، `title`، `reverse` / `وارونه`، `is_digit`، `is_alpha`، `is_alnum` و `format`.

## مجموعه‌ها و دیکشنری
`insert`، `extend`، `index_of`، `count`، `clear`، `unique` / `یکتا`، `flatten` / `تخت`، `chunks` / `بخش‌بندی`، `sort_by_length`، `get`، `set`، `delete`، `merge`، `copy`، `enumerate` و `zip`.

## داده، رمزگذاری و زمان
`json_parse` / `تجزیه_جیسون`، `json_stringify` / `ساخت_جیسون`، `base64_encode`، `base64_decode`، `hash`، `url_encode`، `url_decode`، `regex_test`، `regex_replace`، `regex_findall`، `now` / `اکنون`، `today` / `امروز`، `date_add_days`، `path_join`، `path_name`، `path_extension`، `path_stem`، `random`، `random_int` / `عدد_تصادفی` و `random_choice` / `انتخاب_تصادفی`.

تابع `hash` فقط برای هش عمومی است و برای ذخیرهٔ گذرواژه مناسب نیست. برای گذرواژه باید از الگوریتم اختصاصی و کند مانند Argon2id استفاده شود.

## مرز امنیتی
این نسخه دسترسی آزاد به فایل‌سیستم، اجرای فرمان سیستم‌عامل یا شبکه را در اختیار برنامه قرار نمی‌دهد. چنین قابلیت‌هایی باید بعداً با مجوزدهی صریح و sandbox اضافه شوند.
