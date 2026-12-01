"""Capability-limited interpreter for AHMDev 2.14."""
from dataclasses import dataclass
from pathlib import Path
from .parser import Node, parse
from .errors import AHMDevRuntimeError
from .stdlib import build_builtins


class Environment(dict):
    """Dictionary scope that retains runtime type declarations."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.declared_types = {}


@dataclass
class Function:
    params: list
    body: Node
    closure: dict
    param_types: dict
    return_type: str | None = None

@dataclass
class ClassValue:
    name: str
    methods: dict
    is_struct: bool = False
    base: object = None

    def find_method(self, name):
        if name in self.methods:
            return self.methods[name]
        return self.base.find_method(name) if self.base is not None else None

@dataclass
class Instance:
    klass: ClassValue
    fields: dict

@dataclass
class BoundMethod:
    function: Function
    instance: Instance

@dataclass
class ModuleValue:
    name: str
    exports: dict


class ReturnSignal(Exception):
    def __init__(self, value):
        self.value = value


class BreakSignal(Exception):
    pass


class ContinueSignal(Exception):
    pass


class ThrowSignal(Exception):
    def __init__(self, value):
        self.value = value


class Interpreter:
    MAX_COLLECTION_SIZE = 100_000
    MAX_SOURCE_LENGTH = 1_000_000
    MAX_STRING_LENGTH = 1_000_000
    MAX_NUMBER_BITS = 4_096
    MAX_STRINGIFY_DEPTH = 100

    def __init__(self, output=print, input_fn=input, max_steps=100_000, max_depth=100, trace_hook=None):
        self.output, self.input_fn = output, input_fn
        self.trace_hook = trace_hook
        self.max_steps, self.steps = max_steps, 0
        self.max_depth, self.depth = max_depth, 0
        self.loop_depth = 0
        self.source_path = None
        self.project_root = None
        self._import_stack = set()
        self._module_cache = {}
        self.builtins = build_builtins(self)
        self.globals = Environment(self.builtins)

    def safe_range(self, *args):
        values = [int(x) for x in args]
        result = range(*values)
        if len(result) > self.MAX_COLLECTION_SIZE:
            raise ValueError("range بیش از حد بزرگ است")
        return list(result)

    def dictionary_keys(self, value):
        if not isinstance(value, dict):
            raise TypeError("keys فقط روی دیکشنری کار می‌کند")
        return list(value.keys())

    def dictionary_values(self, value):
        if not isinstance(value, dict):
            raise TypeError("values فقط روی دیکشنری کار می‌کند")
        return list(value.values())

    def dictionary_has(self, value, key):
        if not isinstance(value, dict):
            raise TypeError("has فقط روی دیکشنری کار می‌کند")
        return key in value

    def array_push(self, value, item):
        if not isinstance(value, list):
            raise TypeError("push فقط روی آرایه کار می‌کند")
        if len(value) >= self.MAX_COLLECTION_SIZE:
            raise ValueError("ظرفیت آرایه تکمیل شده است")
        value.append(item)
        return value

    def array_pop(self, value, index=-1):
        if not isinstance(value, list):
            raise TypeError("pop فقط روی آرایه کار می‌کند")
        return value.pop(int(index))

    def array_remove(self, value, item):
        if not isinstance(value, list):
            raise TypeError("remove فقط روی آرایه کار می‌کند")
        value.remove(item)
        return value

    def type_name(self, value):
        if value is None: return "null"
        if isinstance(value, bool): return "boolean"
        if isinstance(value, (int, float)): return "number"
        if isinstance(value, str): return "string"
        if isinstance(value, list): return "array"
        if isinstance(value, dict): return "dictionary"
        if isinstance(value, Function): return "function"
        if isinstance(value, BoundMethod): return "method"
        if isinstance(value, ClassValue): return "class"
        if isinstance(value, ModuleValue): return "module"
        if isinstance(value, Instance): return "struct" if value.klass.is_struct else "instance"
        return "native"

    def stringify(self, value, _seen=None, _depth=0):
        if _depth > self.MAX_STRINGIFY_DEPTH:
            raise ValueError("عمق تبدیل مقدار به رشته بیش از حد مجاز است")
        if value is True: return "true"
        if value is False: return "false"
        if value is None: return "null"
        if isinstance(value, ClassValue): return f"<class {value.name}>"
        if isinstance(value, ModuleValue): return f"<module {value.name}>"
        if isinstance(value, Instance):
            kind = "struct" if value.klass.is_struct else "instance"
            return f"<{value.klass.name} {kind}>"
        if isinstance(value, (list, dict)):
            if _seen is None:
                _seen = set()
            identity = id(value)
            if identity in _seen:
                return "[<cycle>]" if isinstance(value, list) else "{<cycle>}"
            _seen.add(identity)
            try:
                if isinstance(value, list):
                    result = "[" + ", ".join(self.stringify(x, _seen, _depth + 1) for x in value) + "]"
                else:
                    result = "{" + ", ".join(self.stringify(k, _seen, _depth + 1) + ": " + self.stringify(v, _seen, _depth + 1) for k, v in value.items()) + "}"
            finally:
                _seen.remove(identity)
            if len(result) > self.MAX_STRING_LENGTH:
                raise ValueError("خروجی رشته‌ای بیش از حد مجاز است")
            return result
        result = str(value)
        if len(result) > self.MAX_STRING_LENGTH:
            raise ValueError("خروجی رشته‌ای بیش از حد مجاز است")
        return result

    def check_value_size(self, value, node):
        if isinstance(value, (str, list, tuple, dict)):
            limit = self.MAX_STRING_LENGTH if isinstance(value, str) else self.MAX_COLLECTION_SIZE
            if len(value) > limit:
                raise AHMDevRuntimeError("اندازهٔ مقدار از سقف مجاز بیشتر است", node.token.line, node.token.column)
        if isinstance(value, int) and not isinstance(value, bool) and value.bit_length() > self.MAX_NUMBER_BITS:
            raise AHMDevRuntimeError("اندازهٔ عدد صحیح از سقف مجاز بیشتر است", node.token.line, node.token.column)
        return value

    def tick(self, node):
        self.steps += 1
        if self.steps > self.max_steps:
            raise AHMDevRuntimeError("محدودیت گام‌های اجرای برنامه تمام شد",
                                     node.token.line, node.token.column)

    def run_file(self, filename):
        path = Path(filename).resolve()
        if path.suffix.casefold() != ".ahmdev":
            raise AHMDevRuntimeError("پسوند رسمی فایل برنامه .ahmdev است")
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as error:
            raise AHMDevRuntimeError(f"خواندن فایل ناموفق بود: {error}") from error
        previous_source, previous_root = self.source_path, self.project_root
        self.source_path = path
        self.project_root = path.parent.resolve()
        self._module_cache.clear()
        try:
            return self.run(text, source_path=path)
        finally:
            self.source_path, self.project_root = previous_source, previous_root

    def _import_file(self, relative, env, alias=None, node=None):
        if self.source_path is None:
            raise AHMDevRuntimeError("import فقط هنگام اجرای فایل .ahmdev مجاز است")
        candidate = (self.source_path.parent / str(relative)).resolve()
        if candidate.suffix:
            if candidate.suffix.casefold() != ".ahmdev":
                raise AHMDevRuntimeError("پسوند ماژول باید .ahmdev باشد")
        else:
            candidate = candidate.with_suffix(".ahmdev")
        # Prefer the canonical lowercase suffix, but read older projects whose
        # files used the historical uppercase spelling.
        if not candidate.is_file() and candidate.suffix == ".ahmdev":
            legacy_candidate = candidate.with_suffix(".AHMDev")
            if legacy_candidate.is_file():
                candidate = legacy_candidate
        root = self.project_root or self.source_path.parent.resolve()
        try:
            candidate.relative_to(root)
        except ValueError as error:
            raise AHMDevRuntimeError("import خارج از پوشهٔ اصلی برنامه مجاز نیست") from error
        if not candidate.is_file():
            raise AHMDevRuntimeError(f"ماژول پیدا نشد: {candidate.name}")
        if candidate in self._import_stack:
            raise AHMDevRuntimeError("چرخهٔ import شناسایی شد")
        if alias is not None and alias in env:
            raise AHMDevRuntimeError(f"نام مستعار ماژول از قبل تعریف شده است: {alias}",
                                     node.token.line if node else 1, node.token.column if node else 1)
        if alias is not None and candidate in self._module_cache:
            env[alias] = self._module_cache[candidate]
            return
        try:
            text = candidate.read_text(encoding="utf-8")
        except OSError as error:
            raise AHMDevRuntimeError(f"خواندن ماژول ناموفق بود: {error}") from error
        if len(text) > self.MAX_SOURCE_LENGTH:
            raise AHMDevRuntimeError("حجم ماژول از سقف مجاز بیشتر است")
        self._import_stack.add(candidate)
        previous = self.source_path
        self.source_path = candidate
        try:
            if alias is None:
                self.execute(parse(text), env)
            else:
                module_env = Environment(self.builtins)
                self.execute(parse(text), module_env)
                exports = {key: value for key, value in module_env.items()
                           if key not in self.builtins}
                module = ModuleValue(candidate.stem, exports)
                self._module_cache[candidate] = module
                env[alias] = module
        finally:
            self.source_path = previous
            self._import_stack.remove(candidate)

    def run(self, source, source_path=None):
        self.steps = 0
        if source_path is not None:
            self.source_path = Path(source_path).resolve()
            if self.project_root is None:
                self.project_root = self.source_path.parent
        if not isinstance(source, str):
            raise AHMDevRuntimeError("کد ورودی باید رشته باشد")
        if len(source) > self.MAX_SOURCE_LENGTH:
            raise AHMDevRuntimeError("حجم کد منبع از سقف مجاز بیشتر است")
        tree = parse(source)
        self.execute(tree, self.globals)
        return None

    def execute(self, node, env):
        self.tick(node)
        kind, values = node.kind, node.values
        if self.trace_hook is not None and kind != "block":
            self.trace_hook(node, env)
        if kind == "block":
            for statement in values[0]:
                self.execute(statement, env)
        elif kind == "let":
            value = self.evaluate(values[1], env)
            annotation = values[2] if len(values) > 2 else None
            if annotation is not None:
                self.ensure_type(value, annotation, env, node)
                env.declared_types[values[0]] = annotation
            elif hasattr(env, "declared_types"):
                env.declared_types.pop(values[0], None)
            env[values[0]] = value
        elif kind == "assign":
            name = values[0]
            if name not in env:
                raise AHMDevRuntimeError(f"متغیر تعریف نشده: {name}", node.token.line, node.token.column)
            value = self.evaluate(values[1], env)
            annotation = getattr(env, "declared_types", {}).get(name)
            if annotation is not None:
                self.ensure_type(value, annotation, env, node)
            env[name] = value
        elif kind == "assign_index":
            container = self.evaluate(values[0], env)
            index = self.evaluate(values[1], env)
            value = self.evaluate(values[2], env)
            try:
                if isinstance(container, list) and isinstance(index, int):
                    container[index] = value
                elif isinstance(container, dict):
                    if index not in container and len(container) >= self.MAX_COLLECTION_SIZE:
                        raise ValueError("ظرفیت دیکشنری تکمیل شده است")
                    container[index] = value
                else:
                    raise TypeError("فقط آرایه و دیکشنری قابل تغییر با اندیس هستند")
            except (TypeError, IndexError, KeyError, ValueError) as error:
                raise AHMDevRuntimeError(f"انتساب به اندیس نامعتبر است: {error}",
                                         node.token.line, node.token.column) from error
        elif kind == "assign_attribute":
            target = self.evaluate(values[0], env)
            value = self.evaluate(values[2], env)
            if not isinstance(target, Instance):
                raise AHMDevRuntimeError("ویژگی فقط روی نمونهٔ کلاس یا ساختار قابل انتساب است", node.token.line, node.token.column)
            if values[1] not in target.fields and len(target.fields) >= self.MAX_COLLECTION_SIZE:
                raise AHMDevRuntimeError("تعداد ویژگی‌های نمونه بیش از حد مجاز است", node.token.line, node.token.column)
            target.fields[values[1]] = self.check_value_size(value, node)
        elif kind == "print":
            self.output(self.stringify(self.evaluate(values[0], env)))
        elif kind == "expr":
            self.evaluate(values[0], env)
        elif kind == "fn":
            env[values[0]] = Function(values[1], values[2], env, values[3], values[4])
        elif kind == "class":
            name, base_name, declarations, is_struct = values
            base = env.get(base_name) if base_name is not None else None
            if base_name is not None and not isinstance(base, ClassValue):
                raise AHMDevRuntimeError(f"کلاس پایه تعریف نشده یا کلاس نیست: {base_name}", node.token.line, node.token.column)
            if is_struct and base is not None:
                raise AHMDevRuntimeError("ساختارها در این نسخه از کلاس ارث‌بری نمی‌کنند", node.token.line, node.token.column)
            if base is not None and base.is_struct:
                raise AHMDevRuntimeError("کلاس نمی‌تواند از ساختار ارث‌بری کند", node.token.line, node.token.column)
            methods = {}
            for declaration in declarations:
                method_name, params, body, param_types, return_type = declaration.values
                if method_name in methods:
                    raise AHMDevRuntimeError(f"متد تکراری در {name}: {method_name}", node.token.line, node.token.column)
                methods[method_name] = Function(params, body, env, param_types, return_type)
            env[name] = ClassValue(name, methods, is_struct, base)
        elif kind == "if":
            branch = values[1] if self.truth(self.evaluate(values[0], env)) else values[2]
            if branch:
                self.execute(branch, env)
        elif kind == "while":
            self.loop_depth += 1
            try:
                while self.truth(self.evaluate(values[0], env)):
                    try:
                        self.execute(values[1], env)
                    except ContinueSignal:
                        continue
                    except BreakSignal:
                        break
            finally:
                self.loop_depth -= 1
        elif kind == "do_while":
            body, condition = values
            self.loop_depth += 1
            try:
                while True:
                    try:
                        self.execute(body, env)
                    except ContinueSignal:
                        pass
                    except BreakSignal:
                        break
                    if not self.truth(self.evaluate(condition, env)):
                        break
            finally:
                self.loop_depth -= 1
        elif kind == "repeat":
            count = self.evaluate(values[0], env)
            if isinstance(count, bool) or not isinstance(count, int):
                raise AHMDevRuntimeError("تعداد تکرار باید عدد صحیح باشد",
                                         node.token.line, node.token.column)
            if count < 0 or count > self.MAX_COLLECTION_SIZE:
                raise AHMDevRuntimeError("تعداد تکرار خارج از محدوده است",
                                         node.token.line, node.token.column)
            self.loop_depth += 1
            try:
                for _ in range(count):
                    try:
                        self.execute(values[1], env)
                    except ContinueSignal:
                        continue
                    except BreakSignal:
                        break
            finally:
                self.loop_depth -= 1
        elif kind == "loop":
            self.loop_depth += 1
            try:
                while True:
                    try:
                        self.execute(values[0], env)
                    except ContinueSignal:
                        continue
                    except BreakSignal:
                        break
            finally:
                self.loop_depth -= 1
        elif kind == "for":
            name, iterable_node, body = values
            iterable = self.evaluate(iterable_node, env)
            if not isinstance(iterable, (list, tuple, str, range, dict)):
                raise AHMDevRuntimeError(
                    "مقدار سمت راست for باید آرایه، دیکشنری، رشته یا بازه باشد",
                    node.token.line, node.token.column)
            if len(iterable) > self.MAX_COLLECTION_SIZE:
                raise AHMDevRuntimeError("تعداد عناصر حلقه بیش از حد مجاز است",
                                         node.token.line, node.token.column)
            self.loop_depth += 1
            try:
                for item in iterable:
                    env[name] = item
                    try:
                        self.execute(body, env)
                    except ContinueSignal:
                        continue
                    except BreakSignal:
                        break
            finally:
                self.loop_depth -= 1
        elif kind == "break":
            if self.loop_depth == 0:
                raise AHMDevRuntimeError("break فقط داخل حلقه مجاز است",
                                         node.token.line, node.token.column)
            raise BreakSignal()
        elif kind == "continue":
            if self.loop_depth == 0:
                raise AHMDevRuntimeError("continue فقط داخل حلقه مجاز است",
                                         node.token.line, node.token.column)
            raise ContinueSignal()
        elif kind == "throw":
            value = self.evaluate(values[0], env)
            raise ThrowSignal(value)
        elif kind == "import":
            alias = values[1] if len(values) > 1 else None
            self._import_file(values[0], env, alias, node)
        elif kind == "try":
            body, catch_name, catch_body, finally_body = values
            try:
                self.execute(body, env)
            except ThrowSignal as signal:
                if catch_body is None:
                    raise
                if catch_name is not None:
                    env[catch_name] = signal.value
                self.execute(catch_body, env)
            finally:
                if finally_body is not None:
                    self.execute(finally_body, env)
        elif kind == "return":
            if self.depth == 0:
                raise AHMDevRuntimeError("return فقط داخل تابع مجاز است", node.token.line, node.token.column)
            result = None if values[0] is None else self.evaluate(values[0], env)
            raise ReturnSignal(result)

    def matches_type(self, value, type_name, env):
        aliases = {
            "عدد": "number", "عددصحیح": "int", "صحیح": "int",
            "اعشاری": "float", "رشته": "string", "متن": "string",
            "بولی": "boolean", "آرایه": "array", "دیکشنری": "dictionary",
            "هیچ": "void", "هر": "any",
        }
        expected = aliases.get(type_name, type_name).lower()
        if expected in ("any", "object"):
            return True
        if expected == "number":
            return isinstance(value, (int, float)) and not isinstance(value, bool)
        if expected == "int":
            return isinstance(value, int) and not isinstance(value, bool)
        if expected == "float":
            return isinstance(value, float)
        if expected in ("string", "str"):
            return isinstance(value, str)
        if expected in ("boolean", "bool"):
            return isinstance(value, bool)
        if expected in ("array", "list"):
            return isinstance(value, list)
        if expected in ("dictionary", "dict"):
            return isinstance(value, dict)
        if expected in ("void", "null"):
            return value is None
        if expected == "function":
            return isinstance(value, (Function, BoundMethod))
        if expected == "class":
            return isinstance(value, ClassValue)
        expected_class = env.get(type_name)
        if isinstance(expected_class, ClassValue) and isinstance(value, Instance):
            current = value.klass
            while current is not None:
                if current is expected_class:
                    return True
                current = current.base
        return False

    def ensure_type(self, value, type_name, env, node):
        if not self.matches_type(value, type_name, env):
            raise AHMDevRuntimeError(
                f"نوع ناسازگار: مقدار با نوع اعلام‌شدهٔ {type_name} سازگار نیست",
                node.token.line, node.token.column)

    def invoke_function(self, function, args, node, receiver=None):
        if len(args) != len(function.params):
            raise AHMDevRuntimeError("تعداد آرگومان‌های تابع نادرست است", node.token.line, node.token.column)
        if self.depth >= self.max_depth:
            raise AHMDevRuntimeError("عمق فراخوانی بیش از حد است", node.token.line, node.token.column)
        local = Environment(function.closure)
        local.declared_types.update(getattr(function.closure, "declared_types", {}))
        if receiver is not None:
            local["this"] = receiver
        local.update(zip(function.params, args))
        for parameter, annotation in function.param_types.items():
            local.declared_types[parameter] = annotation
            self.ensure_type(local[parameter], annotation, local, node)
        self.depth += 1
        saved_loop_depth = self.loop_depth
        self.loop_depth = 0
        try:
            try:
                self.execute(function.body, local)
            except ReturnSignal as signal:
                if function.return_type is not None:
                    self.ensure_type(signal.value, function.return_type, local, node)
                return signal.value
            if function.return_type is not None:
                self.ensure_type(None, function.return_type, local, node)
            return None
        finally:
            self.loop_depth = saved_loop_depth
            self.depth -= 1

    def truth(self, value):
        return bool(value)

    def evaluate(self, node, env):
        self.tick(node)
        kind, values = node.kind, node.values
        if kind == "literal":
            return values[0]
        if kind == "name":
            if values[0] not in env:
                raise AHMDevRuntimeError(f"نام تعریف نشده: {values[0]}", node.token.line, node.token.column)
            return env[values[0]]
        if kind == "array":
            result = [self.evaluate(item, env) for item in values[0]]
            if len(result) > self.MAX_COLLECTION_SIZE:
                raise AHMDevRuntimeError("ظرفیت آرایه بیش از حد مجاز است",
                                         node.token.line, node.token.column)
            return result
        if kind == "dictionary":
            result = {}
            for key_node, value_node in values[0]:
                key = self.evaluate(key_node, env)
                try:
                    if key in result:
                        raise AHMDevRuntimeError("کلید تکراری در دیکشنری",
                                                 node.token.line, node.token.column)
                    result[key] = self.evaluate(value_node, env)
                except TypeError as error:
                    raise AHMDevRuntimeError("کلید دیکشنری باید تغییرناپذیر باشد",
                                             node.token.line, node.token.column) from error
            if len(result) > self.MAX_COLLECTION_SIZE:
                raise AHMDevRuntimeError("ظرفیت دیکشنری بیش از حد مجاز است",
                                         node.token.line, node.token.column)
            return result
        if kind == "index":
            container = self.evaluate(values[0], env)
            index = self.evaluate(values[1], env)
            try:
                if isinstance(container, (list, tuple, str)) and not isinstance(index, int):
                    raise TypeError("اندیس آرایه و رشته باید عدد صحیح باشد")
                return container[index]
            except (TypeError, IndexError, KeyError) as error:
                raise AHMDevRuntimeError(f"دسترسی به اندیس نامعتبر است: {error}",
                                         node.token.line, node.token.column) from error
        if kind == "attribute":
            target = self.evaluate(values[0], env)
            name = values[1]
            if isinstance(target, ModuleValue):
                if name in target.exports:
                    return target.exports[name]
                raise AHMDevRuntimeError(f"عضو صادرنشده یا تعریف‌نشده در ماژول: {name}", node.token.line, node.token.column)
            if not isinstance(target, Instance):
                raise AHMDevRuntimeError("ویژگی فقط روی نمونهٔ کلاس، ساختار یا ماژول قابل خواندن است", node.token.line, node.token.column)
            if name in target.fields:
                return target.fields[name]
            method = target.klass.find_method(name)
            if method is not None:
                return BoundMethod(method, target)
            raise AHMDevRuntimeError(f"ویژگی تعریف نشده: {name}", node.token.line, node.token.column)
        if kind == "unary":
            value = self.evaluate(values[1], env)
            if values[0] == "-":
                return self.check_value_size(-value, node)
            if values[0] == "+":
                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    raise AHMDevRuntimeError("عملگر + فقط روی عدد کار می‌کند", node.token.line, node.token.column)
                return value
            return not self.truth(value)
        if kind == "binary":
            op, left_node, right_node = values
            left = self.evaluate(left_node, env)
            if op == "AND":
                return self.truth(left) and self.truth(self.evaluate(right_node, env))
            if op == "OR":
                return self.truth(left) or self.truth(self.evaluate(right_node, env))
            right = self.evaluate(right_node, env)
            if op == "+" and isinstance(left, (str, list, tuple)) and type(left) is type(right):
                limit = self.MAX_STRING_LENGTH if isinstance(left, str) else self.MAX_COLLECTION_SIZE
                if len(left) + len(right) > limit:
                    raise AHMDevRuntimeError("حاصل اتصال از سقف اندازه بیشتر است", node.token.line, node.token.column)
            if op == "*" and isinstance(left, (str, list, tuple)) and isinstance(right, int):
                limit = self.MAX_STRING_LENGTH if isinstance(left, str) else self.MAX_COLLECTION_SIZE
                if len(left) * max(0, right) > limit:
                    raise AHMDevRuntimeError("حاصل تکرار از سقف اندازه بیشتر است", node.token.line, node.token.column)
            if op == "*" and isinstance(right, (str, list, tuple)) and isinstance(left, int):
                limit = self.MAX_STRING_LENGTH if isinstance(right, str) else self.MAX_COLLECTION_SIZE
                if len(right) * max(0, left) > limit:
                    raise AHMDevRuntimeError("حاصل تکرار از سقف اندازه بیشتر است", node.token.line, node.token.column)
            if op == "**" and isinstance(right, int) and abs(right) > self.MAX_NUMBER_BITS:
                raise AHMDevRuntimeError("توان عددی از سقف مجاز بیشتر است", node.token.line, node.token.column)
            operations = {
                "+": lambda: left + right, "-": lambda: left - right,
                "*": lambda: left * right, "/": lambda: left / right,
                "//": lambda: left // right, "%": lambda: left % right,
                "**": lambda: left ** right, "==": lambda: left == right,
                "!=": lambda: left != right, "<": lambda: left < right,
                "<=": lambda: left <= right, ">": lambda: left > right,
                ">=": lambda: left >= right, "IN": lambda: left in right,
            }
            try:
                return self.check_value_size(operations[op](), node)
            except (TypeError, ValueError, ZeroDivisionError, KeyError, OverflowError) as error:
                raise AHMDevRuntimeError(f"عملیات نامعتبر: {error}",
                                         node.token.line, node.token.column) from error
        if kind == "call":
            callee = self.evaluate(values[0], env)
            args = [self.evaluate(arg, env) for arg in values[1]]
            if isinstance(callee, ClassValue):
                instance = Instance(callee, {})
                initializer = next((callee.find_method(key) for key in ("init", "آغاز", "سازنده") if callee.find_method(key) is not None), None)
                if initializer is None:
                    if args:
                        raise AHMDevRuntimeError("این کلاس سازندهٔ init ندارد و آرگومان نمی‌پذیرد", node.token.line, node.token.column)
                else:
                    self.invoke_function(initializer, args, node, instance)
                return instance
            if isinstance(callee, BoundMethod):
                return self.invoke_function(callee.function, args, node, callee.instance)
            if isinstance(callee, Function):
                return self.invoke_function(callee, args, node)
            if callable(callee):
                try:
                    return callee(*args)
                except Exception as error:
                    raise AHMDevRuntimeError(f"خطا در تابع داخلی: {error}",
                                             node.token.line, node.token.column) from error
            raise AHMDevRuntimeError("این مقدار قابل فراخوانی نیست",
                                     node.token.line, node.token.column)
        raise AHMDevRuntimeError(f"گره ناشناخته: {kind}", node.token.line, node.token.column)
