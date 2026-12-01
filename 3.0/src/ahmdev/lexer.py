"""Tokenizer with Persian and English keyword aliases."""
from dataclasses import dataclass
from .errors import AHMDevSyntaxError


@dataclass(frozen=True)
class Token:
    kind: str
    value: object
    line: int
    column: int


KEYWORDS = {
    "let": "LET", "بگذار": "LET", "متغیر": "LET",
    "fn": "FN", "تابع": "FN",
    "if": "IF", "اگر": "IF",
    "elif": "ELIF", "وگرنه_اگر": "ELIF",
    "else": "ELSE", "وگرنه": "ELSE",
    "while": "WHILE", "تاوقتی": "WHILE", "تا_وقتی": "WHILE",
    "return": "RETURN", "بازگردان": "RETURN", "برگردان": "RETURN",
    "try": "TRY", "تلاش": "TRY", "catch": "CATCH", "بگیر": "CATCH",
    "finally": "FINALLY", "سرانجام": "FINALLY", "throw": "THROW", "پرتاب": "THROW",
    "import": "IMPORT", "وارد": "IMPORT",
    "true": "TRUE", "درست": "TRUE",
    "false": "FALSE", "نادرست": "FALSE",
    "null": "NULL", "تهی": "NULL",
    "and": "AND", "و": "AND",
    "or": "OR", "یا": "OR",
    "not": "NOT", "نه": "NOT",
    "print": "PRINT", "چاپ": "PRINT",
    "for": "FOR", "برای": "FOR", "in": "IN", "در": "IN",
    "break": "BREAK", "بشکن": "BREAK",
    "continue": "CONTINUE", "ادامه": "CONTINUE",
    "do": "DO", "انجام": "DO",
    "repeat": "REPEAT", "تکرار": "REPEAT",
    "loop": "LOOP", "همیشه": "LOOP",
    "class": "CLASS", "کلاس": "CLASS",
    "struct": "STRUCT", "ساختار": "STRUCT",
    "this": "THIS", "این": "THIS",
    "extends": "EXTENDS", "ارث_ببر": "EXTENDS",
    "as": "AS", "به_عنوان": "AS",
}
TWO_CHAR = {"==", "!=", "<=", ">=", "//", "**", "->"}
ONE_CHAR = set("+-*/%(){}[],=:<>.")

class Lexer:
    def __init__(self, source):
        self.source, self.i, self.line, self.col = source, 0, 1, 1
        self.tokens = []

    def advance(self):
        ch = self.source[self.i]
        self.i += 1
        if ch == "\n":
            self.line, self.col = self.line + 1, 1
        else:
            self.col += 1
        return ch

    def tokenize(self):
        while self.i < len(self.source):
            ch = self.source[self.i]
            if ch in " \t\r":
                self.advance()
                continue
            if ch == "\n":
                self.advance()
                continue
            if ch == "#":
                while self.i < len(self.source) and self.source[self.i] != "\n":
                    self.advance()
                continue
            line, col = self.line, self.col
            if ch == '"':
                self.advance()
                chars = []
                while self.i < len(self.source) and self.source[self.i] != '"':
                    c = self.advance()
                    if c == "\\":
                        if self.i >= len(self.source):
                            raise AHMDevSyntaxError("رشته ناقص است", line, col)
                        esc = self.advance()
                        chars.append({"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\"}.get(esc, esc))
                    else:
                        chars.append(c)
                if self.i >= len(self.source):
                    raise AHMDevSyntaxError("رشته بسته نشده است", line, col)
                self.advance()
                self.tokens.append(Token("STRING", "".join(chars), line, col))
                continue
            if ch.isdigit():
                start = self.i
                while self.i < len(self.source) and self.source[self.i].isdigit():
                    self.advance()
                if self.i + 1 < len(self.source) and self.source[self.i] == "." and self.source[self.i + 1].isdigit():
                    self.advance()
                    while self.i < len(self.source) and self.source[self.i].isdigit():
                        self.advance()
                    value = float(self.source[start:self.i])
                else:
                    value = int(self.source[start:self.i])
                self.tokens.append(Token("NUMBER", value, line, col))
                continue
            if ch.isalpha() or ch == "_" or ord(ch) > 127:
                start = self.i
                while self.i < len(self.source):
                    c = self.source[self.i]
                    if c.isalnum() or c == "_" or ord(c) > 127:
                        self.advance()
                    else:
                        break
                word = self.source[start:self.i]
                self.tokens.append(Token(KEYWORDS.get(word, "IDENT"), word, line, col))
                continue
            two = self.source[self.i:self.i + 2]
            if two in TWO_CHAR:
                self.advance()
                self.advance()
                self.tokens.append(Token(two, two, line, col))
                continue
            if ch in ONE_CHAR:
                self.advance()
                self.tokens.append(Token(ch, ch, line, col))
                continue
            raise AHMDevSyntaxError(f"نویسهٔ ناشناخته: {ch}", line, col)
        self.tokens.append(Token("EOF", None, self.line, self.col))
        return self.tokens


def tokenize(source):
    return Lexer(source).tokenize()
