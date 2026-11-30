# کتابخانهٔ استاندارد AHMDev 1.9.1

کتابخانهٔ استاندارد مجموعه‌ای از توابع داخلی را در زمان اجرا در اختیار برنامه می‌گذارد. این فهرست به نسخهٔ 1.9.1 مربوط است؛ برای جزئیات پیاده‌سازی و نام‌های فارسی به فایل `1.9.1/docs/STANDARD_LIBRARY_FA.md` در مخزن مراجعه کنید.

## توابع پایهٔ سازگار

توابع پایهٔ نسخهٔ 1.00 حفظ شده‌اند؛ از جمله:

`len`, `str`, `int`, `float`, `type`, `range`, `input`, `keys`, `values`, `has`, `push`, `append`, `pop`, `remove`, `contains`, `sum`, `min`, `max`, `abs`, `round`, `sorted`.

## ریاضی و آمار

`sqrt`, `pow`, `floor`, `ceil`, `trunc`, `factorial`, `gcd`, `lcm`, `log`, `log10`, `exp`, `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `degrees`, `radians`, `mean`, `median`, `stdev`, `variance`, `clamp` و ثابت‌های `pi` و `e`.

## رشته‌ها

`upper`, `lower`, `trim`, `split`, `join`, `replace`, `starts_with`, `ends_with`, `substring`, `repeat`, `title`, `reverse`, `is_digit`, `is_alpha`, `is_alnum`, `is_empty`, `format`.

## مجموعه‌ها و دیکشنری

`insert`, `extend`, `index_of`, `count`, `clear`, `unique`, `flatten`, `chunks`, `sort_by_length`, `get`, `set`, `delete`, `merge`, `copy`, `enumerate`, `zip`.

## داده و تبدیل

`json_parse`, `json_stringify`, `base64_encode`, `base64_decode`, `url_encode`, `url_decode`.

## هش و عبارت منظم

`hash`, `regex_test`, `regex_replace`, `regex_findall`.

**هشدار:** تابع `hash` ابزار هش عمومی است و نباید به‌عنوان الگوریتم ذخیره‌سازی گذرواژه استفاده شود. برای ذخیرهٔ گذرواژه به الگوریتم‌های تخصصی و کندِ password hashing نیاز است.

## تاریخ، مسیر و تصادف

`now`, `today`, `date_add_days`, `path_join`, `path_name`, `path_extension`, `path_stem`, `random`, `random_int`, `random_choice`.

## نام‌های فارسی

برای بسیاری از توابع، نام فارسی نیز در دسترس است؛ مانند `ریشه`, `توان`, `میانگین`, `میانه`, `بزرگ`, `کوچک`, `پاکسازی`, `تقسیم`, `اتصال`, `جایگزینی`, `وارونه`, `یکتا`, `تخت`, `بخش‌بندی`, `امروز`, `اکنون`.

## امنیت و مرزها

توابع داخلی این نسخه دسترسی آزاد به نوشتن فایل، اجرای فرایند سیستم‌عامل یا شبکه را در اختیار برنامه نمی‌گذارند. این محدودیت بخشی از مرز امنیتی فعلی runtime است.

## مرجع کامل

- [مرجع فارسی در مخزن](https://github.com/amirhossin1395/AHMDev/blob/main/1.9.1/docs/STANDARD_LIBRARY_FA.md)
- [مرجع انگلیسی در مخزن](https://github.com/amirhossin1395/AHMDev/blob/main/1.9.1/docs/STANDARD_LIBRARY_EN.md)

نام و رفتار نهایی هر تابع باید از پیاده‌سازی و آزمون‌های همان نسخه تأیید شود.
