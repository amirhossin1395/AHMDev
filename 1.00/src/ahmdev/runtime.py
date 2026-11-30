"""Capability-limited interpreter for AHMDev."""
from dataclasses import dataclass
from .parser import Node, parse
from .errors import AHMDevRuntimeError

@dataclass
class Function:
    params: list
    body: Node
    closure: dict

class ReturnSignal(Exception):
    def __init__(self, value):
        self.value = value

class BreakSignal(Exception):
    pass

class ContinueSignal(Exception):
    pass

class Interpreter:
    def __init__(self, output=print, input_fn=input, max_steps=100_000, max_depth=100):
        self.output, self.input_fn = output, input_fn
        self.max_steps, self.steps = max_steps, 0
        self.max_depth, self.depth = max_depth, 0
        self.loop_depth = 0
        self.globals = {
            "len": lambda x: len(x),
            "str": self.stringify,
            "int": lambda x: int(x),
            "float": lambda x: float(x),
            "type": self.type_name,
            "range": self.safe_range,
            "input": lambda prompt="": self.input_fn(str(prompt)),
        }

    def safe_range(self, *args):
        values = [int(x) for x in args]
        result = range(*values)
        if len(result) > 100_000:
            raise ValueError("range بیش از حد بزرگ است")
        return list(result)

    def type_name(self, value):
        if value is None: return "null"
        if isinstance(value, bool): return "boolean"
        if isinstance(value, (int, float)): return "number"
        if isinstance(value, str): return "string"
        if isinstance(value, list): return "array"
        if isinstance(value, Function): return "function"
        return "native"

    def stringify(self, value):
        if value is True: return "true"
        if value is False: return "false"
        if value is None: return "null"
        if isinstance(value, list):
            return "[" + ", ".join(self.stringify(x) for x in value) + "]"
        return str(value)

    def tick(self, node):
        self.steps += 1
        if self.steps > self.max_steps:
            raise AHMDevRuntimeError("محدودیت گام‌های اجرای برنامه تمام شد",
                                     node.token.line, node.token.column)

    def run(self, source):
        self.steps = 0
        tree = parse(source)
        self.execute(tree, self.globals)
        return None

    def execute(self, node, env):
        self.tick(node)
        kind, values = node.kind, node.values
        if kind == "block":
            for statement in values[0]:
                self.execute(statement, env)
        elif kind == "let":
            env[values[0]] = self.evaluate(values[1], env)
        elif kind == "assign":
            name = values[0]
            if name not in env:
                raise AHMDevRuntimeError(f"متغیر تعریف نشده: {name}", node.token.line, node.token.column)
            env[name] = self.evaluate(values[1], env)
        elif kind == "print":
            self.output(self.stringify(self.evaluate(values[0], env)))
        elif kind == "expr":
            self.evaluate(values[0], env)
        elif kind == "fn":
            env[values[0]] = Function(values[1], values[2], env)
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
        elif kind == "for":
            name, iterable_node, body = values
            iterable = self.evaluate(iterable_node, env)
            if not isinstance(iterable, (list, tuple, str, range)):
                raise AHMDevRuntimeError(
                    "مقدار سمت راست for باید آرایه، رشته یا بازه باشد",
                    node.token.line, node.token.column)
            if len(iterable) > 100_000:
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
        elif kind == "return":
            if self.depth == 0:
                raise AHMDevRuntimeError("return فقط داخل تابع مجاز است", node.token.line, node.token.column)
            result = None if values[0] is None else self.evaluate(values[0], env)
            raise ReturnSignal(result)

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
            return [self.evaluate(item, env) for item in values[0]]
        if kind == "unary":
            value = self.evaluate(values[1], env)
            return -value if values[0] == "-" else not self.truth(value)
        if kind == "binary":
            op, left_node, right_node = values
            left = self.evaluate(left_node, env)
            if op == "AND":
                return self.truth(left) and self.truth(self.evaluate(right_node, env))
            if op == "OR":
                return self.truth(left) or self.truth(self.evaluate(right_node, env))
            right = self.evaluate(right_node, env)
            operations = {
                "+": lambda: left + right, "-": lambda: left - right,
                "*": lambda: left * right, "/": lambda: left / right,
                "%": lambda: left % right, "==": lambda: left == right,
                "!=": lambda: left != right, "<": lambda: left < right,
                "<=": lambda: left <= right, ">": lambda: left > right,
                ">=": lambda: left >= right,
            }
            try:
                return operations[op]()
            except (TypeError, ValueError, ZeroDivisionError, KeyError) as error:
                raise AHMDevRuntimeError(f"عملیات نامعتبر: {error}",
                                         node.token.line, node.token.column) from error
        if kind == "call":
            callee = self.evaluate(values[0], env)
            args = [self.evaluate(arg, env) for arg in values[1]]
            if isinstance(callee, Function):
                if len(args) != len(callee.params):
                    raise AHMDevRuntimeError("تعداد آرگومان‌های تابع نادرست است",
                                             node.token.line, node.token.column)
                if self.depth >= self.max_depth:
                    raise AHMDevRuntimeError("عمق فراخوانی بیش از حد است",
                                             node.token.line, node.token.column)
                local = dict(callee.closure)
                local.update(zip(callee.params, args))
                self.depth += 1
                saved_loop_depth = self.loop_depth
                self.loop_depth = 0
                try:
                    try:
                        self.execute(callee.body, local)
                    except ReturnSignal as signal:
                        return signal.value
                    return None
                finally:
                    self.loop_depth = saved_loop_depth
                    self.depth -= 1
            if callable(callee):
                try:
                    return callee(*args)
                except Exception as error:
                    raise AHMDevRuntimeError(f"خطا در تابع داخلی: {error}",
                                             node.token.line, node.token.column) from error
            raise AHMDevRuntimeError("این مقدار قابل فراخوانی نیست",
                                     node.token.line, node.token.column)
        raise AHMDevRuntimeError(f"گره ناشناخته: {kind}", node.token.line, node.token.column)
