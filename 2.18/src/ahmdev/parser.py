"""Recursive-descent statement parser and Pratt expression parser."""
from dataclasses import dataclass
from .lexer import tokenize
from .errors import AHMDevSyntaxError


@dataclass
class Node:
    kind: str
    values: tuple
    token: object


class Parser:
    PRECEDENCE = {
        "OR": 1, "AND": 2, "==": 3, "!=": 3, "IN": 4,
        "<": 4, "<=": 4, ">": 4, ">=": 4,
        "+": 5, "-": 5, "*": 6, "/": 6, "//": 6, "%": 6, "**": 7,
    }

    def __init__(self, tokens):
        self.tokens, self.i = tokens, 0

    @property
    def current(self):
        return self.tokens[self.i]

    def take(self):
        token = self.current
        if token.kind != "EOF":
            self.i += 1
        return token

    def accept(self, kind):
        if self.current.kind == kind:
            return self.take()
        return None

    def expect(self, kind, message=None):
        token = self.accept(kind)
        if token is None:
            t = self.current
            raise AHMDevSyntaxError(message or f"Expected {kind}", t.line, t.column)
        return token

    def parse(self):
        body = []
        while self.current.kind != "EOF":
            body.append(self.statement())
        return Node("block", (body,), self.current)

    def block(self):
        opening = self.expect("{", "آکولاد باز مورد انتظار بود")
        body = []
        while self.current.kind not in ("}", "EOF"):
            body.append(self.statement())
        self.expect("}", "آکولاد بسته مورد انتظار بود")
        return Node("block", (body,), opening)

    def if_statement(self, token):
        condition = self.expression()
        yes = self.block()
        no = None
        if self.accept("ELIF"):
            no = self.if_statement(self.tokens[self.i - 1])
        elif self.accept("ELSE"):
            if self.accept("IF"):
                no = self.if_statement(self.tokens[self.i - 1])
            else:
                no = self.block()
        return Node("if", (condition, yes, no), token)

    def statement(self):
        t = self.current
        if self.accept("LET"):
            name = self.expect("IDENT", "نام متغیر لازم است")
            annotation = None
            if self.accept(":"):
                annotation = self.expect("IDENT", "نام نوع داده لازم است").value
            self.expect("=", "علامت = لازم است")
            return Node("let", (name.value, self.expression(), annotation), t)
        if self.accept("FN"):
            name = self.expect("IDENT", "نام تابع لازم است")
            self.expect("(", "پرانتز باز لازم است")
            params = []
            param_types = {}
            if self.current.kind != ")":
                while True:
                    param_name = self.expect("IDENT", "نام پارامتر لازم است").value
                    params.append(param_name)
                    if self.accept(":"):
                        param_types[param_name] = self.expect("IDENT", "نوع پارامتر لازم است").value
                    if not self.accept(","):
                        break
            self.expect(")", "پرانتز بسته لازم است")
            if len(params) != len(set(params)):
                raise AHMDevSyntaxError("پارامتر تکراری است", t.line, t.column)
            return_type = None
            if self.accept("->"):
                return_type = self.expect("IDENT", "نوع خروجی تابع لازم است").value
            return Node("fn", (name.value, params, self.block(), param_types, return_type), t)
        if self.current.kind in ("CLASS", "STRUCT"):
            declaration = self.take()
            name = self.expect("IDENT", "نام کلاس یا ساختار لازم است")
            base_name = self.expect("IDENT", "نام کلاس پایه لازم است").value if self.accept("EXTENDS") else None
            self.expect("{", "آکولاد باز کلاس لازم است")
            members = []
            while self.current.kind not in ("}", "EOF"):
                if self.current.kind != "FN":
                    raise AHMDevSyntaxError("در این نسخه اعضای کلاس باید با fn تعریف شوند", self.current.line, self.current.column)
                members.append(self.statement())
            self.expect("}", "آکولاد بستهٔ کلاس لازم است")
            return Node("class", (name.value, base_name, members, declaration.kind == "STRUCT"), declaration)
        if self.accept("IF"):
            return self.if_statement(t)
        if self.accept("WHILE"):
            return Node("while", (self.expression(), self.block()), t)
        if self.accept("DO"):
            body = self.block()
            self.expect("WHILE", "بعد از بدنهٔ do، شرط while لازم است")
            return Node("do_while", (body, self.expression()), t)
        if self.accept("REPEAT"):
            count = self.expression()
            return Node("repeat", (count, self.block()), t)
        if self.accept("LOOP"):
            return Node("loop", (self.block(),), t)
        if self.accept("FOR"):
            name = self.expect("IDENT", "نام متغیر حلقه لازم است")
            self.expect("IN", "کلیدواژهٔ in یا در لازم است")
            return Node("for", (name.value, self.expression(), self.block()), t)
        if self.accept("BREAK"):
            return Node("break", (), t)
        if self.accept("CONTINUE"):
            return Node("continue", (), t)
        if self.accept("RETURN"):
            value = None if self.current.kind in ("}", "EOF") else self.expression()
            return Node("return", (value,), t)
        if self.accept("THROW"):
            return Node("throw", (self.expression(),), t)
        if self.accept("IMPORT"):
            path = self.expect("STRING", "مسیر ماژول باید رشته باشد")
            alias = self.expect("IDENT", "نام مستعار ماژول لازم است").value if self.accept("AS") else None
            return Node("import", (path.value, alias), t)
        if self.accept("TRY"):
            body = self.block()
            catch_name = None
            catch_body = None
            finally_body = None
            if self.accept("CATCH"):
                if self.current.kind == "IDENT":
                    catch_name = self.take().value
                catch_body = self.block()
            if self.accept("FINALLY"):
                finally_body = self.block()
            if catch_body is None and finally_body is None:
                raise AHMDevSyntaxError("try باید catch یا finally داشته باشد", t.line, t.column)
            return Node("try", (body, catch_name, catch_body, finally_body), t)
        if self.accept("PRINT"):
            return Node("print", (self.expression(),), t)

        expression = self.expression()
        if self.accept("="):
            value = self.expression()
            if expression.kind == "name":
                return Node("assign", (expression.values[0], value), t)
            if expression.kind == "index":
                return Node("assign_index", (expression.values[0], expression.values[1], value), t)
            if expression.kind == "attribute":
                return Node("assign_attribute", (expression.values[0], expression.values[1], value), t)
            raise AHMDevSyntaxError("سمت چپ انتساب باید متغیر، اندیس یا ویژگی باشد", t.line, t.column)
        return Node("expr", (expression,), t)

    def expression(self, min_prec=1):
        t = self.current
        if self.accept("NUMBER") or self.accept("STRING"):
            left = Node("literal", (t.value,), t)
        elif self.accept("TRUE"):
            left = Node("literal", (True,), t)
        elif self.accept("FALSE"):
            left = Node("literal", (False,), t)
        elif self.accept("NULL"):
            left = Node("literal", (None,), t)
        elif self.accept("IDENT"):
            left = Node("name", (t.value,), t)
        elif self.accept("THIS"):
            left = Node("name", ("this",), t)
        elif self.current.kind in ("-", "+", "NOT"):
            op = self.take().kind
            left = Node("unary", (op, self.expression(7)), t)
        elif self.accept("("):
            left = self.expression()
            self.expect(")", "پرانتز بسته لازم است")
        elif self.accept("["):
            items = []
            if self.current.kind != "]":
                items.append(self.expression())
                while self.accept(","):
                    items.append(self.expression())
            self.expect("]", "براکت بسته لازم است")
            left = Node("array", (items,), t)
        elif self.accept("{"):
            entries = []
            if self.current.kind != "}":
                while True:
                    key = self.expression()
                    self.expect(":", "بعد از کلید دیکشنری باید : بیاید")
                    value = self.expression()
                    entries.append((key, value))
                    if not self.accept(","):
                        break
            self.expect("}", "آکولاد بستهٔ دیکشنری لازم است")
            left = Node("dictionary", (entries,), t)
        else:
            raise AHMDevSyntaxError("عبارت معتبر نیست", t.line, t.column)

        while True:
            if self.current.kind == ".":
                if 8 < min_prec:
                    break
                attribute_token = self.take()
                attribute_name = self.expect("IDENT", "نام ویژگی بعد از نقطه لازم است")
                left = Node("attribute", (left, attribute_name.value), attribute_token)
                continue
            if self.current.kind == "(":
                if 8 < min_prec:
                    break
                call_token = self.take()
                args = []
                if self.current.kind != ")":
                    args.append(self.expression())
                    while self.accept(","):
                        args.append(self.expression())
                self.expect(")", "پرانتز بستهٔ فراخوانی لازم است")
                left = Node("call", (left, args), call_token)
                continue
            if self.current.kind == "[":
                if 8 < min_prec:
                    break
                index_token = self.take()
                index = self.expression()
                self.expect("]", "براکت بستهٔ اندیس لازم است")
                left = Node("index", (left, index), index_token)
                continue
            op = self.current.kind
            precedence = self.PRECEDENCE.get(op, 0)
            if precedence < min_prec:
                break
            op_token = self.take()
            right = self.expression(precedence if op == "**" else precedence + 1)
            left = Node("binary", (op, left, right), op_token)
        return left


def parse(source):
    return Parser(tokenize(source)).parse()
