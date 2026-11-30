# نصب و راه‌اندازی

## پیش‌نیازها

- Python نسخهٔ 3.10 یا جدیدتر
- دسترسی به مخزن AHMDev
- ترمینال یا PowerShell
- ویرایشگر متنی دلخواه؛ برای تجربه بهتر می‌توان از افزونه AHMDev در VS Code استفاده کرد.

## دریافت پروژه

مخزن را دریافت کنید:

```bash
git clone https://github.com/amirhossin1395/AHMDev.git
cd AHMDev
```

برای کار با خط 1.9.1:

```bash
cd 1.9.1
```

## نصب در حالت توسعه

```bash
python -m pip install -e ".[dev]"
```

این دستور بسته را در محیط Python جاری به‌صورت editable نصب می‌کند و وابستگی‌های توسعه را نیز نصب می‌کند.

## بررسی نصب

```bash
ahm --version
```

اگر فرمان `ahm` در PATH شناخته نشد، مطمئن شوید محیط مجازی فعال است یا از اجرای ماژول استفاده کنید:

```bash
python -m ahmdev --version
```

## اجرای برنامه

```bash
ahm run examples/all_features.AHMDev
```

بررسی فایل بدون اجرای آن:

```bash
ahm check examples/all_features.AHMDev
```

## REPL

برای ورود به محیط تعاملی:

```bash
ahm repl
```

## محیط مجازی پیشنهادی

Linux و macOS:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -e ".[dev]"
```

## خطاهای رایج

- **Python قدیمی است:** نسخهٔ Python را با `python --version` بررسی کنید.
- **فرمان ahm پیدا نمی‌شود:** محیط مجازی را فعال و بسته را دوباره نصب کنید.
- **فایل پیدا نمی‌شود:** مسیر نسبی را از پوشهٔ درست اجرا کنید.
- **متن فارسی به‌هم‌ریخته است:** فایل را با UTF-8 ذخیره کنید و از ترمینالی با پشتیبانی Unicode استفاده کنید.

## افزونهٔ ویرایشگر

افزونهٔ AHMDev Language Support برای VS Code در Marketplace منتشر شده است:
https://marketplace.visualstudio.com/items?itemName=ahm.ahmdev-language

افزونه تجربهٔ ویرایش را بهتر می‌کند؛ برای اجرای برنامه همچنان به مفسر AHMDev نیاز دارید.
