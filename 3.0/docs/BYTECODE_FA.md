# کامپایلر و ماشین مجازی Bytecode در AHMDev 3.0

این backend کد منبع AHMDev را به فایل قابل‌حمل `.ahmbc` تبدیل می‌کند. فایل bytecode یک قالب JSON نسخه‌دار با فهرست دستورهاست و برای اجرا به parser یا فایل منبع نیاز ندارد.

## نصب و استفاده

```bash
python -m pip install -e .
ahm compile main.AHMDev
ahm bytecode-run main.ahmbc
```

تعیین مسیر خروجی:

```bash
ahm compile main.AHMDev -o build/program.ahmbc
```

## دستورهای زبان پشتیبانی‌شده در backend اولیه

متغیر و انتساب، print، عبارت‌ها و عملگرها، short-circuit منطقی، آرایه و دیکشنری، اندیس‌گذاری و انتساب اندیس، فراخوانی built-inها و توابع AHMDev، شرط، while، do-while، repeat، loop، for، break، continue و return.

کدهای bytecode قبل از اجرا اعتبارسنجی می‌شوند. VM محدودیت تعداد دستورها، عمق فراخوانی، اندازهٔ مجموعه‌ها، رشته‌ها و اعداد را اعمال می‌کند.

## محدودیت‌های فعلی

کلاس‌ها و وراثت، ویژگی‌ها و متدها، import ماژول، try/catch/finally و throw هنوز در backend bytecode پیاده‌سازی نشده‌اند. برای این ساختارها کامپایلر خطای روشن می‌دهد؛ مفسر اصلی همچنان مسیر سازگار و کامل‌تر اجرای زبان است.

این backend یک VM بایت‌کد است، نه تولیدکنندهٔ فایل اجرایی Native. تولید کد ماشین و self-hosting در مراحل بعدی قرار دارند.
