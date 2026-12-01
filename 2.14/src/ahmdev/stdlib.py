"""Expanded, dependency-free standard library for AHMDev 1.9.1.

The functions exposed here are deliberately small wrappers around Python's
well-tested standard library. No eval/exec or unrestricted process execution
is exposed to AHMDev programs.
"""
import base64
import hashlib
import json
import math
import random
import re
import statistics
import string
from datetime import date, datetime, timedelta, timezone
from pathlib import PurePath
from urllib.parse import quote, unquote
from .go_bridge import go_call


def build_builtins(vm):
    def require_list(value, name="تابع"):
        if not isinstance(value, list):
            raise TypeError(f"{name} فقط روی آرایه کار می‌کند")
        return value

    def require_string(value, name="تابع"):
        if not isinstance(value, str):
            raise TypeError(f"{name} فقط روی رشته کار می‌کند")
        return value

    def require_dict(value, name="تابع"):
        if not isinstance(value, dict):
            raise TypeError(f"{name} فقط روی دیکشنری کار می‌کند")
        return value

    def clamp(value, low, high):
        return max(low, min(value, high))

    def chunks(items, size):
        items = list(items)
        size = int(size)
        if size <= 0:
            raise ValueError("اندازه بخش باید مثبت باشد")
        return [items[i:i + size] for i in range(0, len(items), size)]

    def unique(items):
        result = []
        for item in items:
            if item not in result:
                result.append(item)
        return result

    def flatten(items):
        result = []
        for item in items:
            if isinstance(item, (list, tuple)):
                result.extend(item)
            else:
                result.append(item)
        return result

    def join(items, separator=""):
        parts = [str(item) for item in items]
        separator = str(separator)
        if len(parts) > vm.MAX_COLLECTION_SIZE or sum(map(len, parts)) + max(0, len(parts) - 1) * len(separator) > vm.MAX_STRING_LENGTH:
            raise ValueError("خروجی اتصال از سقف اندازه بیشتر است")
        return separator.join(parts)

    def split(value, separator=None):
        return require_string(value, "split").split(separator)

    def replace(value, old, new):
        return require_string(value, "replace").replace(str(old), str(new))

    def starts_with(value, prefix):
        return require_string(value, "starts_with").startswith(str(prefix))

    def ends_with(value, suffix):
        return require_string(value, "ends_with").endswith(str(suffix))

    def substring(value, start, end=None):
        return require_string(value, "substring")[int(start):None if end is None else int(end)]

    def repeat(value, count):
        count = int(count)
        value = str(value)
        if count < 0 or count > vm.MAX_COLLECTION_SIZE or len(value) * count > vm.MAX_STRING_LENGTH:
            raise ValueError("حاصل تکرار از سقف اندازه بیشتر است")
        return value * count

    def title_case(value):
        return require_string(value, "title").title()

    def trim(value):
        return require_string(value, "trim").strip()

    def reverse(value):
        if isinstance(value, str):
            return value[::-1]
        if isinstance(value, (list, tuple)):
            return list(reversed(value))
        raise TypeError("reverse فقط روی رشته یا آرایه کار می‌کند")

    def sort_by_length(items):
        return sorted(items, key=lambda item: len(str(item)))

    def dict_get(value, key, default=None):
        return require_dict(value, "get").get(key, default)

    def dict_set(value, key, item):
        require_dict(value, "set")
        if key not in value and len(value) >= vm.MAX_COLLECTION_SIZE:
            raise ValueError("ظرفیت دیکشنری تکمیل شده است")
        value[key] = item
        return value

    def dict_delete(value, key):
        require_dict(value, "delete")
        return value.pop(key)

    def list_insert(value, index, item):
        require_list(value, "insert")
        if len(value) >= vm.MAX_COLLECTION_SIZE:
            raise ValueError("ظرفیت آرایه تکمیل شده است")
        value.insert(int(index), item)
        return value

    def list_extend(value, items):
        require_list(value, "extend")
        additions = list(items)
        if len(value) + len(additions) > vm.MAX_COLLECTION_SIZE:
            raise ValueError("ظرفیت آرایه تکمیل شده است")
        value.extend(additions)
        return value

    def list_index(value, item):
        return require_list(value, "index").index(item)

    def list_count(value, item):
        return require_list(value, "count").count(item)

    def list_clear(value):
        require_list(value, "clear").clear()
        return value

    def safe_json_parse(value):
        value = require_string(value, "json_parse")
        if len(value) > vm.MAX_STRING_LENGTH:
            raise ValueError("ورودی JSON بیش از حد بزرگ است")
        return json.loads(value)

    def safe_json_stringify(value):
        result = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        if len(result) > vm.MAX_STRING_LENGTH:
            raise ValueError("خروجی JSON بیش از حد بزرگ است")
        return result

    def digest(value, algorithm="sha256"):
        algorithm = str(algorithm).lower()
        if algorithm not in {"sha256", "sha384", "sha512", "sha1", "md5"}:
            raise ValueError("الگوریتم هش پشتیبانی نمی‌شود")
        return hashlib.new(algorithm, str(value).encode("utf-8")).hexdigest()

    def encode_base64(value):
        return base64.b64encode(str(value).encode("utf-8")).decode("ascii")

    def decode_base64(value):
        return base64.b64decode(str(value), validate=True).decode("utf-8")

    def regex_test(pattern, value):
        return re.search(str(pattern), str(value)) is not None

    def regex_replace(pattern, replacement, value):
        return re.sub(str(pattern), str(replacement), str(value))

    def regex_findall(pattern, value):
        return re.findall(str(pattern), str(value))

    def date_now():
        return datetime.now().astimezone().isoformat(timespec="seconds")

    def date_today():
        return date.today().isoformat()

    def date_add_days(value, days):
        parsed = date.fromisoformat(str(value))
        return (parsed + timedelta(days=int(days))).isoformat()

    def path_join(*parts):
        return str(PurePath(*(str(part) for part in parts)))

    def path_name(value):
        return PurePath(str(value)).name

    def path_extension(value):
        return PurePath(str(value)).suffix

    def path_stem(value):
        return PurePath(str(value)).stem

    def random_int(low, high):
        return random.randint(int(low), int(high))

    def random_choice(items):
        items = list(items)
        if not items:
            raise ValueError("انتخاب از مجموعه خالی ممکن نیست")
        return random.choice(items)

    def random_float():
        return random.random()

    def _safe_input(prompt=""):
        prompt = str(prompt)
        if len(prompt) > vm.MAX_STRING_LENGTH:
            raise ValueError("متن ورودی بیش از حد بزرگ است")
        value = vm.input_fn(prompt)
        if not isinstance(value, str) or len(value) > vm.MAX_STRING_LENGTH:
            raise ValueError("پاسخ ورودی بیش از حد بزرگ است")
        return value

    def math_call(name):
        return getattr(math, name)

    builtins = {
        # Existing 1.00 API: names and behavior are retained.
        "len": len, "str": vm.stringify, "int": int, "float": float,
        "type": vm.type_name, "range": vm.safe_range,
        "input": _safe_input,
        "keys": vm.dictionary_keys, "values": vm.dictionary_values,
        "has": vm.dictionary_has, "push": vm.array_push,
        "append": vm.array_push, "pop": vm.array_pop,
        "remove": vm.array_remove, "contains": lambda c, x: x in c,
        "sum": sum, "min": min, "max": max, "abs": abs,
        "round": round, "sorted": sorted,
        "طول": len, "رشته": vm.stringify, "عددصحیح": int,
        "عدداعشاری": float, "نوع": vm.type_name, "بازه": vm.safe_range,
        "ورودی": _safe_input,
        "کلیدها": vm.dictionary_keys, "مقدارها": vm.dictionary_values,
        "دارد": vm.dictionary_has, "افزودن": vm.array_push,
        "حذف_آخر": vm.array_pop, "حذف": vm.array_remove,
        "جمع": sum, "کمینه": min, "بیشینه": max, "قدر_مطلق": abs,

        # Numeric and statistical helpers.
        "sqrt": math.sqrt, "pow": pow, "floor": math.floor,
        "ceil": math.ceil, "trunc": math.trunc, "factorial": math.factorial,
        "gcd": math.gcd, "lcm": math.lcm, "log": math.log,
        "log10": math.log10, "exp": math.exp, "sin": math.sin,
        "cos": math.cos, "tan": math.tan, "asin": math.asin,
        "acos": math.acos, "atan": math.atan, "degrees": math.degrees,
        "radians": math.radians, "pi": math.pi, "e": math.e,
        "mean": statistics.mean, "median": statistics.median,
        "stdev": statistics.stdev, "variance": statistics.variance,
        "clamp": clamp,

        # Text helpers.
        "upper": lambda s: require_string(s, "upper").upper(),
        "lower": lambda s: require_string(s, "lower").lower(),
        "trim": trim, "split": split, "join": join, "replace": replace,
        "starts_with": starts_with, "ends_with": ends_with,
        "substring": substring, "repeat": repeat, "title": title_case,
        "reverse": reverse, "is_digit": lambda s: require_string(s).isdigit(),
        "is_alpha": lambda s: require_string(s).isalpha(),
        "is_alnum": lambda s: require_string(s).isalnum(),
        "is_empty": lambda x: len(x) == 0,
        "format": lambda template, *args: str(template).format(*args),

        # Collection and dictionary helpers.
        "insert": list_insert, "extend": list_extend, "index_of": list_index,
        "count": list_count, "clear": list_clear, "unique": unique,
        "flatten": flatten, "chunks": chunks, "sort_by_length": sort_by_length,
        "get": dict_get, "set": dict_set, "delete": dict_delete,
        "merge": lambda a, b: {**require_dict(a), **require_dict(b)},
        "copy": lambda x: x.copy(), "enumerate": lambda x: [[i, v] for i, v in enumerate(x)],
        "zip": lambda a, b: [[x, y] for x, y in zip(a, b)],

        # Data formats, encoding and hashes.
        "json_parse": safe_json_parse, "json_stringify": safe_json_stringify,
        "base64_encode": encode_base64, "base64_decode": decode_base64,
        "hash": digest, "url_encode": lambda s: quote(str(s), safe=""),
        "url_decode": lambda s: unquote(str(s)),
        "regex_test": regex_test, "regex_replace": regex_replace,
        "regex_findall": regex_findall,

        # Date, time, paths and random utilities.
        "now": date_now, "today": date_today, "date_add_days": date_add_days,
        "path_join": path_join, "path_name": path_name,
        "path_extension": path_extension, "path_stem": path_stem,
        "random": random_float, "random_int": random_int,
        "random_choice": random_choice,
        "go": go_call,

        # Common Persian aliases.
        "ریشه": math.sqrt, "توان": pow, "کف": math.floor,
        "سقف": math.ceil, "میانگین": statistics.mean,
        "میانه": statistics.median, "محدودکردن": clamp,
        "بزرگ": lambda s: require_string(s).upper(),
        "کوچک": lambda s: require_string(s).lower(),
        "پاکسازی": trim, "تقسیم": split, "اتصال": join,
        "جایگزینی": replace, "وارونه": reverse,
        "یکتا": unique, "تخت": flatten, "بخش‌بندی": chunks,
        "تجزیه_جیسون": safe_json_parse, "ساخت_جیسون": safe_json_stringify,
        "امروز": date_today, "اکنون": date_now,
        "عدد_تصادفی": random_int, "انتخاب_تصادفی": random_choice,
    }
    return builtins
