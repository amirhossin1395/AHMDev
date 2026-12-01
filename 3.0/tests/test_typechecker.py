from ahmdev.typechecker import check_source


def test_static_typecheck_accepts_typed_persian_and_english_programs():
    source = (
        'let name: string = "AHMDev"\n'
        'fn twice(value: number) -> number { return value * 2 }\n'
        'print twice(4)\n'
        'بگذار عنوان: رشته = "سلام"\n'
        'تابع اندازه(متن: رشته) -> عدد { بازگردان طول(متن) }\n'
        'چاپ اندازه(عنوان)\n'
    )
    assert check_source(source) == []


def test_static_typecheck_reports_typed_variable_mismatch_with_location():
    diagnostics = check_source('let age: number = "old"\n')
    assert len(diagnostics) == 1
    assert diagnostics[0].line == 1
    assert "expected number, inferred string" in str(diagnostics[0])


def test_static_typecheck_reports_assignment_mismatch():
    diagnostics = check_source('let age: int = 12\nage = "twelve"\n')
    assert any("assignment to age" in item.message for item in diagnostics)


def test_static_typecheck_reports_function_argument_and_return_mismatch():
    source = (
        'fn twice(value: number) -> number { return "wrong" }\n'
        'twice("wrong")\n'
    )
    diagnostics = check_source(source)
    assert any("return value" in item.message for item in diagnostics)
    assert any("argument 1 of twice" in item.message for item in diagnostics)


def test_static_typecheck_reports_wrong_function_arity():
    diagnostics = check_source('fn add(a: number, b: number) -> number { return a + b }\nadd(1)\n')
    assert any("expects 2 arguments, got 1" in item.message for item in diagnostics)


def test_static_typecheck_preserves_dynamic_compatibility():
    assert check_source('let value = get_runtime_value()\nprint value\n') == []


def test_static_typecheck_accepts_numeric_widening():
    assert check_source('let amount: number = 4.5\nlet ratio: float = 2\n') == []


def test_static_typecheck_reports_invalid_repeat_counter():
    diagnostics = check_source('repeat "three" { print 1 }\n')
    assert any("repeat count must be int" in item.message for item in diagnostics)


def test_static_typecheck_understands_string_concatenation():
    assert check_source('let greeting: string = "hello" + " world"\n') == []
