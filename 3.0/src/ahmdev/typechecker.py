"""Conservative static type analysis for AHMDev source code.

The checker validates explicit annotations and known function signatures. Unknown
expressions remain dynamic (any), so existing untyped programs keep working.
"""
from dataclasses import dataclass

from .parser import Node, parse


ALIASES = {
    "عدد": "number", "عددصحیح": "int", "صحیح": "int",
    "اعشاری": "float", "رشته": "string", "متن": "string",
    "بولی": "boolean", "آرایه": "array", "دیکشنری": "dictionary",
    "هیچ": "void", "هر": "any", "شیء": "object",
}
BUILTINS = {
    "len": "number", "طول": "number", "str": "string", "رشته": "string",
    "int": "int", "عددصحیح": "int", "float": "float", "عدداعشاری": "float",
    "type": "string", "نوع": "string", "range": "array", "بازه": "array",
    "input": "string", "ورودی": "string", "keys": "array", "کلیدها": "array",
    "values": "array", "مقدارها": "array", "has": "boolean", "دارد": "boolean",
    "push": "array", "append": "array", "افزودن": "array", "sum": "number",
    "جمع": "number", "min": "any", "max": "any", "کمینه": "any", "بیشینه": "any",
    "abs": "number", "قدر_مطلق": "number", "round": "number", "sorted": "array",
    "sqrt": "number", "pow": "number", "floor": "int", "ceil": "int",
    "mean": "number", "median": "number", "stdev": "number", "variance": "number",
    "clamp": "number", "upper": "string", "lower": "string", "trim": "string",
    "split": "array", "join": "string", "replace": "string", "substring": "string",
    "repeat": "string", "reverse": "any", "unique": "array", "flatten": "array",
    "json_parse": "any", "json_stringify": "string", "hash": "string",
    "base64_encode": "string", "base64_decode": "string", "regex_test": "boolean",
    "regex_findall": "array", "now": "string", "today": "string",
    "date_add_days": "string", "path_join": "string", "random": "number",
    "random_int": "int", "random_choice": "any", "ریشه": "number",
    "توان": "number", "امروز": "string", "اکنون": "string",
}


@dataclass(frozen=True)
class Diagnostic:
    message: str
    line: int
    column: int

    def __str__(self):
        return f"Type error (line {self.line}, column {self.column}): {self.message}"


def normalize_type(name):
    value = ALIASES.get(str(name), str(name)).lower()
    return value


def compatible(actual, expected):
    actual, expected = normalize_type(actual), normalize_type(expected)
    if "any" in (actual, expected) or expected in ("object",):
        return True
    if actual == expected:
        return True
    if expected == "number" and actual in ("int", "float", "number"):
        return True
    if expected == "float" and actual in ("int", "float"):
        return True
    return False


class TypeChecker:
    def __init__(self):
        self.scopes = [dict(BUILTINS)]
        self.functions = {}
        self.classes = set()
        self.diagnostics = []
        self.return_types = []

    def error(self, node, message):
        token = node.token
        self.diagnostics.append(Diagnostic(message, token.line, token.column))

    def lookup(self, name):
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return "any"

    def declare(self, name, value_type):
        self.scopes[-1][name] = normalize_type(value_type)

    def check_annotation(self, actual, annotation, node, subject):
        expected = normalize_type(annotation)
        if not compatible(actual, expected):
            self.error(node, f"{subject}: expected {expected}, inferred {actual}")

    def infer(self, node):
        if node is None:
            return "void"
        kind, values = node.kind, node.values
        if kind == "literal":
            value = values[0]
            if value is None: return "null"
            if isinstance(value, bool): return "boolean"
            if isinstance(value, int): return "int"
            if isinstance(value, float): return "float"
            if isinstance(value, str): return "string"
        if kind == "name":
            return self.lookup(values[0])
        if kind == "array":
            for item in values[0]:
                self.infer(item)
            return "array"
        if kind == "dictionary":
            for key, value in values[0]:
                self.infer(key)
                self.infer(value)
            return "dictionary"
        if kind == "unary":
            op, operand = values
            actual = self.infer(operand)
            if op in ("-", "+") and actual not in ("int", "float", "number", "any"):
                self.error(node, f"unary {op} requires a number, got {actual}")
            if op == "NOT":
                return "boolean"
            return actual
        if kind == "binary":
            op, left_node, right_node = values
            left, right = self.infer(left_node), self.infer(right_node)
            if op in ("+", "-", "*", "/", "//", "%", "**"):
                if op == "+" and left == right == "string":
                    return "string"
                if op in ("+",) and left == right == "array":
                    return "array"
                if left not in ("int", "float", "number", "any") or right not in ("int", "float", "number", "any"):
                    self.error(node, f"operator {op} requires numeric operands, got {left} and {right}")
                    return "any"
                if op in ("//", "%") and left == right == "int":
                    return "int"
                if op == "/" or "float" in (left, right) or "number" in (left, right):
                    return "number"
                return "int"
            if op in ("==", "!=", "<", "<=", ">", ">=", "IN", "AND", "OR"):
                return "boolean"
        if kind == "index":
            self.infer(values[0])
            self.infer(values[1])
            return "any"
        if kind == "attribute":
            self.infer(values[0])
            return "any"
        if kind == "call":
            callee, args = values
            arg_types = [self.infer(arg) for arg in args]
            if callee.kind == "name":
                name = callee.values[0]
                signature = self.functions.get(name)
                if signature:
                    params, param_types, return_type = signature
                    if len(args) != len(params):
                        self.error(node, f"{name} expects {len(params)} arguments, got {len(args)}")
                    for index, param_name in enumerate(params):
                        expected = param_types.get(param_name)
                        if index < len(arg_types) and expected:
                            self.check_annotation(arg_types[index], expected, args[index],
                                                  f"argument {index + 1} of {name}")
                    return normalize_type(return_type or "any")
                return BUILTINS.get(name, self.lookup(name) if self.lookup(name) != "any" else "any")
            return "any"
        return "any"

    def check_block(self, block):
        for statement in block.values[0]:
            self.check_statement(statement)

    def check_statement(self, node):
        kind, values = node.kind, node.values
        if kind == "block":
            self.check_block(node)
        elif kind == "let":
            name, expression, annotation = values
            actual = self.infer(expression)
            if annotation:
                self.check_annotation(actual, annotation, expression, f"variable {name}")
                actual = normalize_type(annotation)
            self.declare(name, actual)
        elif kind == "assign":
            name, expression = values
            actual = self.infer(expression)
            expected = self.lookup(name)
            if expected != "any":
                self.check_annotation(actual, expected, expression, f"assignment to {name}")
            self.scopes[-1][name] = expected if expected != "any" else actual
        elif kind in ("assign_index", "assign_attribute"):
            for value in values:
                if isinstance(value, Node):
                    self.infer(value)
        elif kind == "fn":
            name, params, body, param_types, return_type = values
            self.functions[name] = (params, param_types, return_type)
            previous = self.scopes
            self.scopes = [dict(scope) for scope in previous]
            self.scopes.append({param: normalize_type(param_types.get(param, "any")) for param in params})
            self.return_types.append(normalize_type(return_type) if return_type else "any")
            self.check_block(body)
            self.return_types.pop()
            self.scopes = previous
            self.declare(name, "function")
        elif kind == "class":
            name, base, members, is_struct = values
            self.classes.add(name)
            self.declare(name, "class")
            for member in members:
                self.check_statement(member)
        elif kind == "if":
            condition, yes, no = values
            self.infer(condition)
            self.check_block(yes)
            if no:
                self.check_statement(no)
        elif kind in ("while", "do_while"):
            if kind == "while":
                condition, body = values
                self.infer(condition)
            else:
                body, condition = values
            self.check_block(body)
            if kind == "do_while":
                self.infer(condition)
        elif kind == "repeat":
            count, body = values
            count_type = self.infer(count)
            if count_type not in ("int", "any"):
                self.error(count, f"repeat count must be int, got {count_type}")
            self.check_block(body)
        elif kind == "loop":
            self.check_block(values[0])
        elif kind == "for":
            name, iterable, body = values
            self.infer(iterable)
            self.scopes.append({name: "any"})
            self.check_block(body)
            self.scopes.pop()
        elif kind == "return":
            value = values[0]
            actual = self.infer(value)
            expected = self.return_types[-1] if self.return_types else None
            if expected and expected != "any":
                self.check_annotation(actual, expected, node, "return value")
        elif kind in ("print", "throw"):
            self.infer(values[0])
        elif kind == "expr":
            self.infer(values[0])
        elif kind == "try":
            body, catch_name, catch_body, finally_body = values
            self.check_block(body)
            if catch_body:
                self.scopes.append({catch_name: "any"} if catch_name else {})
                self.check_block(catch_body)
                self.scopes.pop()
            if finally_body:
                self.check_block(finally_body)
        elif kind == "import":
            alias = values[1] if len(values) > 1 else None
            if alias:
                self.declare(alias, "module")

    def check(self, tree):
        self.check_block(tree)
        return self.diagnostics


def check_source(source):
    return TypeChecker().check(parse(source))
