"""Conservative indentation formatter for AHMDev source files."""
from .lexer import tokenize


def format_source(source, indent_width=4):
    """Normalize leading indentation using lexical brace structure.

    The formatter deliberately preserves tokens, comments, blank lines, and
    statement layout. It only changes leading whitespace, making it safe to
    introduce into existing projects.
    """
    if not isinstance(source, str):
        raise TypeError("source must be a string")
    if not isinstance(indent_width, int) or isinstance(indent_width, bool):
        raise TypeError("indent_width must be an integer")
    if not 1 <= indent_width <= 8:
        raise ValueError("indent_width must be between 1 and 8")

    tokens_by_line = {}
    for token in tokenize(source):
        if token.kind != "EOF":
            tokens_by_line.setdefault(token.line, []).append(token)

    lines = source.splitlines()
    depth = 0
    formatted = []
    for line_number, line in enumerate(lines, start=1):
        stripped = line.lstrip(" \t")
        line_tokens = tokens_by_line.get(line_number, [])
        if not stripped:
            formatted.append("")
            continue

        leading_closes = 0
        for token in line_tokens:
            if token.kind == "}":
                leading_closes += 1
            else:
                break
        line_depth = max(0, depth - leading_closes)
        formatted.append((" " * (line_depth * indent_width)) + stripped.rstrip())

        opens = sum(token.kind == "{" for token in line_tokens)
        closes = sum(token.kind == "}" for token in line_tokens)
        depth = max(0, depth + opens - closes)

    result = "\n".join(formatted)
    if source.endswith(("\n", "\r")):
        result += "\n"
    return result
