"""Verified stack-based virtual machine for AHMDev bytecode."""
from dataclasses import dataclass, field
import math
from .bytecode import Code, verify_code
from .errors import AHMDevRuntimeError


@dataclass
class BytecodeFunction:
    code: Code
    closure: dict


@dataclass
class IteratorState:
    iterator: object


@dataclass
class Frame:
    code: Code
    env: dict
    ip: int = 0
    stack: list = field(default_factory=list)


class BytecodeVM:
    MAX_STEPS = 1_000_000
    MAX_CALL_DEPTH = 100
    MAX_COLLECTION_SIZE = 100_000
    MAX_STRING_LENGTH = 1_000_000
    MAX_NUMBER_BITS = 4096

    def __init__(self, output=print, input_fn=input, max_steps=MAX_STEPS):
        from .runtime import Interpreter
        self.output, self.input_fn = output, input_fn
        self.max_steps = max_steps
        self.steps = 0
        self.helper = Interpreter(output=output, input_fn=input_fn)
        self.globals = dict(self.helper.builtins)
        self.frames = []

    def _error(self, message, instruction):
        return AHMDevRuntimeError(message, instruction.get("line", 1), 1)

    def _check(self, value, ins):
        if isinstance(value, int) and not isinstance(value, bool) and value.bit_length() > self.MAX_NUMBER_BITS:
            raise self._error("عدد از سقف اندازه مجاز بزرگ‌تر است", ins)
        if isinstance(value, float) and not math.isfinite(value):
            raise self._error("عدد اعشاری باید متناهی باشد", ins)
        if isinstance(value, str) and len(value) > self.MAX_STRING_LENGTH:
            raise self._error("رشته از سقف اندازه مجاز بزرگ‌تر است", ins)
        if isinstance(value, (list, dict, tuple)) and len(value) > self.MAX_COLLECTION_SIZE:
            raise self._error("مجموعه از سقف اندازه مجاز بزرگ‌تر است", ins)
        return value

    def _binary(self, op, left, right, ins):
        if op == "+" and type(left) is type(right) and isinstance(left, (str, list, tuple)):
            limit = self.MAX_STRING_LENGTH if isinstance(left, str) else self.MAX_COLLECTION_SIZE
            if len(left) + len(right) > limit: raise self._error("حاصل اتصال بیش از حد بزرگ است", ins)
        if op == "*" and isinstance(left, (str, list, tuple)) and isinstance(right, int):
            limit = self.MAX_STRING_LENGTH if isinstance(left, str) else self.MAX_COLLECTION_SIZE
            if len(left) * max(0, right) > limit: raise self._error("حاصل تکرار بیش از حد بزرگ است", ins)
        if op == "*" and isinstance(right, (str, list, tuple)) and isinstance(left, int):
            limit = self.MAX_STRING_LENGTH if isinstance(right, str) else self.MAX_COLLECTION_SIZE
            if len(right) * max(0, left) > limit: raise self._error("حاصل تکرار بیش از حد بزرگ است", ins)
        if op == "**" and isinstance(right, int) and abs(right) > self.MAX_NUMBER_BITS:
            raise self._error("توان عددی از سقف مجاز بیشتر است", ins)
        operations = {"+": lambda: left + right, "-": lambda: left - right,
                      "*": lambda: left * right, "/": lambda: left / right,
                      "//": lambda: left // right, "%": lambda: left % right,
                      "**": lambda: left ** right}
        try: return self._check(operations[op](), ins)
        except (KeyError, TypeError, ValueError, ZeroDivisionError, OverflowError) as error:
            raise self._error(f"عملیات نامعتبر: {error}", ins) from error

    def run(self, code):
        verify_code(code)
        self.steps = 0
        self.frames = [Frame(code, self.globals)]
        result = None
        while self.frames:
            frame = self.frames[-1]
            if frame.ip >= len(frame.code.instructions):
                self.frames.pop()
                if self.frames: self.frames[-1].stack.append(None)
                continue
            ins = frame.code.instructions[frame.ip]
            frame.ip += 1
            self.steps += 1
            if self.steps > self.max_steps: raise self._error("سقف تعداد دستورهای اجراشده رد شد", ins)
            op, arg, stack = ins["op"], ins.get("arg"), frame.stack
            try:
                if op == "CONST": stack.append(self._check(arg, ins))
                elif op == "LOAD":
                    if arg not in frame.env: raise self._error(f"نام تعریف نشده: {arg}", ins)
                    stack.append(frame.env[arg])
                elif op == "STORE": frame.env[arg] = stack.pop()
                elif op == "POP": stack.pop()
                elif op == "PRINT": self.output(self.helper.stringify(stack.pop()))
                elif op == "JUMP": frame.ip = arg
                elif op == "JUMP_IF_FALSE":
                    if not bool(stack[-1]): frame.ip = arg
                    else: stack.pop()
                elif op == "JUMP_IF_TRUE":
                    if bool(stack[-1]): frame.ip = arg
                    else: stack.pop()
                elif op == "JUMP_IF_FALSE_POP":
                    condition = stack.pop()
                    if not bool(condition): frame.ip = arg
                elif op == "JUMP_IF_TRUE_POP":
                    condition = stack.pop()
                    if bool(condition): frame.ip = arg
                elif op == "BINARY":
                    right, left = stack.pop(), stack.pop()
                    stack.append(self._binary(arg, left, right, ins))
                elif op == "COMPARE":
                    right, left = stack.pop(), stack.pop()
                    operations = {"==": lambda: left == right, "!=": lambda: left != right,
                                  "<": lambda: left < right, "<=": lambda: left <= right,
                                  ">": lambda: left > right, ">=": lambda: left >= right,
                                  "IN": lambda: left in right, ">": lambda: left > right}
                    try: stack.append(operations[arg]())
                    except (KeyError, TypeError, ValueError) as error: raise self._error(f"مقایسه نامعتبر: {error}", ins) from error
                elif op == "UNARY":
                    value = stack.pop()
                    if arg == "-": value = -value
                    elif arg == "+": 
                        if isinstance(value, bool) or not isinstance(value, (int, float)): raise TypeError("عملگر + فقط عدد می‌پذیرد")
                    elif arg == "NOT": value = not bool(value)
                    stack.append(self._check(value, ins))
                elif op == "BUILD_LIST":
                    items = stack[-arg:] if arg else []
                    if arg: del stack[-arg:]
                    stack.append(self._check(list(items), ins))
                elif op == "BUILD_DICT":
                    pairs = []
                    for _ in range(arg): 
                        value, key = stack.pop(), stack.pop()
                        pairs.append((key, value))
                    result_dict = {}
                    for key, value in reversed(pairs):
                        if key in result_dict: raise self._error("کلید تکراری در دیکشنری", ins)
                        result_dict[key] = value
                    stack.append(self._check(result_dict, ins))
                elif op == "LOAD_INDEX":
                    index, target = stack.pop(), stack.pop()
                    try: stack.append(target[index])
                    except (TypeError, IndexError, KeyError) as error: raise self._error(f"اندیس نامعتبر: {error}", ins) from error
                elif op == "STORE_INDEX":
                    value, index, target = stack.pop(), stack.pop(), stack.pop()
                    try:
                        if isinstance(target, list) and isinstance(index, int): target[index] = value
                        elif isinstance(target, dict):
                            if index not in target and len(target) >= self.MAX_COLLECTION_SIZE: raise ValueError("ظرفیت دیکشنری تکمیل شده")
                            target[index] = value
                        else: raise TypeError("این مقدار اندیس‌پذیر و قابل تغییر نیست")
                    except (TypeError, IndexError, KeyError, ValueError) as error: raise self._error(f"انتساب اندیس نامعتبر: {error}", ins) from error
                elif op == "CALL":
                    args = stack[-arg:] if arg else []
                    if arg: del stack[-arg:]
                    callee = stack.pop()
                    if isinstance(callee, BytecodeFunction):
                        if len(args) != len(callee.code.params): raise self._error("تعداد آرگومان‌های تابع نادرست است", ins)
                        if len(self.frames) >= self.MAX_CALL_DEPTH: raise self._error("عمق فراخوانی بیش از حد است", ins)
                        local = dict(callee.closure); local.update(zip(callee.code.params, args))
                        self.frames.append(Frame(callee.code, local))
                    elif callable(callee):
                        try: stack.append(self._check(callee(*args), ins))
                        except Exception as error: raise self._error(f"خطا در تابع داخلی: {error}", ins) from error
                    else: raise self._error("این مقدار قابل فراخوانی نیست", ins)
                elif op == "MAKE_FUNCTION":
                    stack.append(BytecodeFunction(Code.from_dict(arg), frame.env))
                elif op == "RETURN":
                    value = stack.pop()
                    self.frames.pop()
                    if self.frames: self.frames[-1].stack.append(value)
                    else: result = value
                elif op == "GET_ITER":
                    iterable = stack.pop()
                    if not isinstance(iterable, (list, tuple, str, dict, range)): raise self._error("مقدار حلقه قابل پیمایش نیست", ins)
                    if len(iterable) > self.MAX_COLLECTION_SIZE: raise self._error("مجموعه حلقه بیش از حد بزرگ است", ins)
                    stack.append(IteratorState(iter(iterable)))
                elif op == "FOR_NEXT":
                    iterator = frame.env.get(arg["name"])
                    if not isinstance(iterator, IteratorState): raise self._error("حالت iterator نامعتبر است", ins)
                    try: stack.append(next(iterator.iterator))
                    except StopIteration: frame.ip = arg["target"]
                elif op == "CHECK_COUNT":
                    count = stack.pop()
                    if isinstance(count, bool) or not isinstance(count, int) or not 0 <= count <= self.MAX_COLLECTION_SIZE:
                        raise self._error("تعداد تکرار خارج از محدوده است", ins)
                    stack.append(count)
                elif op in ("HALT", "RETURN"):
                    self.frames.pop()
                    if self.frames: self.frames[-1].stack.append(None)
                else: raise self._error(f"دستور ناشناخته: {op}", ins)
            except AHMDevRuntimeError: raise
            except (IndexError, TypeError, ValueError, OverflowError, ZeroDivisionError) as error:
                raise self._error(f"خطای اجرای bytecode: {error}", ins) from error
        return result

    def run_file(self, path):
        from .bytecode import load_bytecode
        return self.run(load_bytecode(path))
