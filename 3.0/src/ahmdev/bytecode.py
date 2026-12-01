"""AHMDev bytecode compiler and portable .ahmbc file format."""
from dataclasses import dataclass
import json
from pathlib import Path
from .parser import parse, Node
from .errors import AHMDevError

FORMAT = "AHMDev-Bytecode"
BYTECODE_VERSION = 1
MAX_BYTECODE_BYTES = 10_000_000
MAX_INSTRUCTIONS = 1_000_000


class BytecodeError(AHMDevError):
    pass


@dataclass
class Code:
    name: str
    params: list
    instructions: list

    def to_dict(self):
        return {"name": self.name, "params": self.params, "instructions": self.instructions}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict) or set(data) != {"name", "params", "instructions"}:
            raise BytecodeError("ساختار code object معتبر نیست")
        if not isinstance(data["name"], str) or not isinstance(data["params"], list) or not isinstance(data["instructions"], list):
            raise BytecodeError("فیلدهای code object معتبر نیستند")
        if len(data["name"]) > 256 or any(not isinstance(item, str) or not item or len(item) > 256 for item in data["params"]):
            raise BytecodeError("نام code object یا پارامتر نامعتبر است")
        if len(data["params"]) != len(set(data["params"])):
            raise BytecodeError("پارامتر تکراری در code object")
        return cls(data["name"], data["params"], data["instructions"])


class Compiler:
    """Compiles the executable core of AHMDev into stack-based bytecode."""

    def __init__(self):
        self.code = None
        self.loops = []

    def emit(self, op, arg=None, node=None):
        self.code.instructions.append({"op": op, "arg": arg,
                                       "line": getattr(getattr(node, "token", None), "line", 1)})
        return len(self.code.instructions) - 1

    def patch(self, index, target):
        instruction = self.code.instructions[index]
        if instruction["op"] == "FOR_NEXT":
            instruction["arg"]["target"] = target
        else:
            instruction["arg"] = target

    def compile(self, source, name="<main>"):
        if not isinstance(source, str) or len(source) > 1_000_000:
            raise BytecodeError("کد منبع باید رشته و حداکثر یک میلیون نویسه باشد")
        from .typechecker import check_source
        diagnostics = check_source(source)
        if diagnostics:
            raise BytecodeError("خطای تحلیل ایستای نوع‌ها: " + "; ".join(map(str, diagnostics)))
        tree = parse(source)
        self.code = Code(name, [], [])
        self.loops = []
        self._block(tree)
        self.emit("HALT")
        if len(self.code.instructions) > MAX_INSTRUCTIONS:
            raise BytecodeError("تعداد دستورهای bytecode بیش از حد مجاز است")
        return self.code

    def _block(self, node):
        for statement in node.values[0]:
            self._statement(statement)

    def _statement(self, node):
        kind, v = node.kind, node.values
        if kind == "block":
            self._block(node)
        elif kind == "let":
            self._expression(v[1]); self.emit("STORE", v[0], node)
        elif kind == "assign":
            self._expression(v[1]); self.emit("STORE", v[0], node)
        elif kind == "print":
            self._expression(v[0]); self.emit("PRINT", node=node)
        elif kind == "expr":
            self._expression(v[0]); self.emit("POP", node=node)
        elif kind == "if":
            self._expression(v[0])
            no_jump = self.emit("JUMP_IF_FALSE_POP", None, node)
            self._statement(v[1])
            if v[2] is not None:
                end_jump = self.emit("JUMP", None, node)
                self.patch(no_jump, len(self.code.instructions))
                self._statement(v[2])
                self.patch(end_jump, len(self.code.instructions))
            else:
                self.patch(no_jump, len(self.code.instructions))
        elif kind == "while":
            start = len(self.code.instructions)
            self._expression(v[0])
            exit_jump = self.emit("JUMP_IF_FALSE_POP", None, node)
            loop = {"breaks": [], "continues": [], "continue": start}
            self.loops.append(loop)
            self._statement(v[1])
            self.emit("JUMP", start, node)
            end = len(self.code.instructions)
            self.patch(exit_jump, end)
            for jump in loop["breaks"]: self.patch(jump, end)
            self.loops.pop()
        elif kind == "do_while":
            start = len(self.code.instructions)
            loop = {"breaks": [], "continues": [], "continue": None}
            self.loops.append(loop)
            self._statement(v[0])
            loop["continue"] = len(self.code.instructions)
            for jump in loop["continues"]: self.patch(jump, loop["continue"])
            self._expression(v[1])
            self.emit("JUMP_IF_TRUE_POP", start, node)
            end = len(self.code.instructions)
            for jump in loop["breaks"]: self.patch(jump, end)
            self.loops.pop()
        elif kind == "repeat":
            counter = f"\u0000ahm_repeat_{len(self.code.instructions)}"
            self._expression(v[0]); self.emit("CHECK_COUNT", node=node); self.emit("STORE", counter, node)
            start = len(self.code.instructions)
            self.emit("LOAD", counter, node); self.emit("CONST", 0, node); self.emit("COMPARE", ">", node)
            exit_jump = self.emit("JUMP_IF_FALSE_POP", None, node)
            loop = {"breaks": [], "continues": [], "continue": None}
            self.loops.append(loop)
            self._statement(v[1])
            loop["continue"] = len(self.code.instructions)
            for jump in loop["continues"]: self.patch(jump, loop["continue"])
            self.emit("LOAD", counter, node); self.emit("CONST", 1, node); self.emit("BINARY", "-", node); self.emit("STORE", counter, node)
            self.emit("JUMP", start, node)
            end = len(self.code.instructions); self.patch(exit_jump, end)
            for jump in loop["breaks"]: self.patch(jump, end)
            self.loops.pop()
        elif kind == "loop":
            start = len(self.code.instructions)
            loop = {"breaks": [], "continue": start}
            self.loops.append(loop); self._statement(v[0]); self.emit("JUMP", start, node)
            end = len(self.code.instructions)
            for jump in loop["breaks"]: self.patch(jump, end)
            self.loops.pop()
        elif kind == "for":
            iterator = f"\u0000ahm_iter_{len(self.code.instructions)}"
            self._expression(v[1]); self.emit("GET_ITER", node=node); self.emit("STORE", iterator, node)
            start = len(self.code.instructions)
            next_jump = self.emit("FOR_NEXT", {"name": iterator, "target": None}, node)
            self.emit("STORE", v[0], node)
            loop = {"breaks": [], "continues": [], "continue": None}
            self.loops.append(loop); self._statement(v[2])
            loop["continue"] = len(self.code.instructions)
            for jump in loop["continues"]: self.patch(jump, loop["continue"])
            self.emit("JUMP", start, node)
            end = len(self.code.instructions); self.patch(next_jump, end)
            for jump in loop["breaks"]: self.patch(jump, end)
            self.loops.pop()
        elif kind == "break":
            if not self.loops: raise BytecodeError("break فقط داخل حلقه مجاز است")
            self.loops[-1]["breaks"].append(self.emit("JUMP", None, node))
        elif kind == "continue":
            if not self.loops: raise BytecodeError("continue فقط داخل حلقه مجاز است")
            loop = self.loops[-1]
            jump = self.emit("JUMP", loop["continue"], node)
            if loop["continue"] is None:
                loop["continues"].append(jump)
        elif kind == "return":
            if v[0] is None: self.emit("CONST", None, node)
            else: self._expression(v[0])
            self.emit("RETURN", node=node)
        elif kind == "fn":
            name, params, body, _param_types, _return_type = v
            parent_code, parent_loops = self.code, self.loops
            child = Compiler()
            child.code = Code(name, list(params), [])
            child.loops = []
            child._statement(body)
            child.emit("CONST", None, node); child.emit("RETURN", node=node)
            self.code, self.loops = parent_code, parent_loops
            self.emit("MAKE_FUNCTION", child.code.to_dict(), node)
            self.emit("STORE", name, node)
        elif kind == "assign_index":
            self._expression(v[0]); self._expression(v[1]); self._expression(v[2])
            self.emit("STORE_INDEX", node=node)
        else:
            raise BytecodeError(f"این ساختار هنوز در کامپایلر bytecode پشتیبانی نمی‌شود: {kind} (line {node.token.line})")

    def _expression(self, node):
        kind, v = node.kind, node.values
        if kind == "literal":
            self.emit("CONST", v[0], node)
        elif kind == "name":
            self.emit("LOAD", v[0], node)
        elif kind == "array":
            for item in v[0]: self._expression(item)
            self.emit("BUILD_LIST", len(v[0]), node)
        elif kind == "dictionary":
            for key, value in v[0]: self._expression(key); self._expression(value)
            self.emit("BUILD_DICT", len(v[0]), node)
        elif kind == "index":
            self._expression(v[0]); self._expression(v[1]); self.emit("LOAD_INDEX", node=node)
        elif kind == "unary":
            self._expression(v[1]); self.emit("UNARY", v[0], node)
        elif kind == "binary":
            op, left, right = v
            if op in ("AND", "OR"):
                self._expression(left)
                jump = self.emit("JUMP_IF_FALSE" if op == "AND" else "JUMP_IF_TRUE", None, node)
                self._expression(right)
                self.patch(jump, len(self.code.instructions))
            else:
                self._expression(left); self._expression(right)
                self.emit("COMPARE" if op in ("==", "!=", "<", "<=", ">", ">=", "IN") else "BINARY", op, node)
        elif kind == "call":
            self._expression(v[0])
            for arg in v[1]: self._expression(arg)
            self.emit("CALL", len(v[1]), node)
        else:
            raise BytecodeError(f"این عبارت هنوز در کامپایلر bytecode پشتیبانی نمی‌شود: {kind} (line {node.token.line})")


def compile_source(source, name="<main>"):
    return Compiler().compile(source, name)


def save_bytecode(code, path):
    payload = {"format": FORMAT, "version": BYTECODE_VERSION, "code": code.to_dict()}
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if len(encoded) > MAX_BYTECODE_BYTES:
        raise BytecodeError("فایل bytecode بیش از حد بزرگ است")
    Path(path).write_bytes(encoded)


def load_bytecode(path):
    raw = Path(path).read_bytes()
    if len(raw) > MAX_BYTECODE_BYTES:
        raise BytecodeError("فایل bytecode بیش از حد بزرگ است")
    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeError, json.JSONDecodeError, RecursionError) as error:
        raise BytecodeError(f"فایل bytecode خراب است: {error}") from error
    if not isinstance(payload, dict) or payload.get("format") != FORMAT or payload.get("version") != BYTECODE_VERSION:
        raise BytecodeError("فرمت یا نسخهٔ bytecode پشتیبانی نمی‌شود")
    code = Code.from_dict(payload.get("code"))
    verify_code(code)
    return code


def verify_code(code, depth=0):
    if depth > 100 or len(code.instructions) > MAX_INSTRUCTIONS:
        raise BytecodeError("ساختار bytecode بیش از حد پیچیده است")
    if not code.instructions:
        raise BytecodeError("کد bytecode خالی است")
    allowed = {"CONST", "LOAD", "STORE", "POP", "PRINT", "JUMP", "JUMP_IF_FALSE",
               "JUMP_IF_TRUE", "JUMP_IF_FALSE_POP", "JUMP_IF_TRUE_POP", "BINARY", "COMPARE", "UNARY", "BUILD_LIST",
               "BUILD_DICT", "LOAD_INDEX", "STORE_INDEX", "CALL", "MAKE_FUNCTION",
               "RETURN", "HALT", "GET_ITER", "FOR_NEXT", "CHECK_COUNT"}
    for index, ins in enumerate(code.instructions):
        if not isinstance(ins, dict) or ins.get("op") not in allowed or not isinstance(ins.get("line"), int):
            raise BytecodeError(f"دستور bytecode نامعتبر در موقعیت {index}")
        op, arg = ins["op"], ins.get("arg")
        if op in ("JUMP", "JUMP_IF_FALSE", "JUMP_IF_TRUE", "JUMP_IF_FALSE_POP", "JUMP_IF_TRUE_POP"):
            if type(arg) is not int or not 0 <= arg < len(code.instructions):
                raise BytecodeError(f"مقصد پرش نامعتبر در دستور {index}")
        if op == "FOR_NEXT":
            if not isinstance(arg, dict) or not isinstance(arg.get("name"), str):
                raise BytecodeError(f"حالت iterator نامعتبر در دستور {index}")
            if type(arg.get("target")) is not int or not 0 <= arg["target"] < len(code.instructions):
                raise BytecodeError(f"مقصد حلقه نامعتبر در دستور {index}")
        if op == "MAKE_FUNCTION":
            verify_code(Code.from_dict(arg), depth + 1)
        if op == "CONST" and not (arg is None or type(arg) in (bool, int, float, str)):
            raise BytecodeError(f"ثابت نامعتبر در دستور {index}")
        if op in ("CALL", "BUILD_LIST", "BUILD_DICT") and (type(arg) is not int or not 0 <= arg <= 100_000):
            raise BytecodeError(f"تعداد آرگومان یا عضو نامعتبر در دستور {index}")
        if op in ("LOAD", "STORE") and (not isinstance(arg, str) or len(arg) > 256):
            raise BytecodeError(f"نام متغیر نامعتبر در دستور {index}")
