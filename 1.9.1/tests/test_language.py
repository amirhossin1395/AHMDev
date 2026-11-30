import pytest
from ahmdev.runtime import Interpreter
from ahmdev.errors import AHMDevError


def execute(source):
    output = []
    Interpreter(output=output.append).run(source)
    return output


def test_persian_keywords_and_identifiers():
    source = 'بگذار نام = "دنیا"\nچاپ "سلام " + نام'
    assert execute(source) == ["سلام دنیا"]


def test_english_keywords():
    assert execute('let name = "World"\nprint "Hello " + name') == ["Hello World"]


def test_mixed_language_functions():
    source = 'تابع مربع(عدد) { بازگردان عدد * عدد }\nprint مربع(7)'
    assert execute(source) == ["49"]


def test_boolean_aliases():
    assert execute('اگر درست و نه نادرست { چاپ "yes" } وگرنه { چاپ "no" }') == ["yes"]


def test_math_and_variables():
    assert execute("let x = 4\nlet y = x * 3 + 1\nprint y") == ["13"]


def test_if_else():
    assert execute('if 2 > 1 { print "yes" } else { print "no" }') == ["yes"]


def test_while_assignment():
    assert execute("let i = 0\nwhile i < 3 { print i\ni = i + 1 }") == ["0", "1", "2"]


def test_function_and_return():
    assert execute("fn twice(x) { return x * 2 }\nprint twice(9)") == ["18"]


def test_array_and_builtins():
    assert execute("let a = [1, 2, 3]\nprint len(a)\nprint type(a)") == ["3", "array"]


def test_undefined_name():
    with pytest.raises(AHMDevError):
        execute("print missing")


def test_loop_budget():
    vm = Interpreter(output=lambda _: None, max_steps=80)
    with pytest.raises(AHMDevError):
        vm.run("while true { print 1 }")


def test_for_loop_over_array():
    assert execute("for item in [2, 4, 6] { print item }") == ["2", "4", "6"]


def test_for_loop_over_range():
    assert execute("for i in range(4) { print i }") == ["0", "1", "2", "3"]


def test_persian_for_loop():
    assert execute("برای عدد در [3, 5] { چاپ عدد }") == ["3", "5"]


def test_break_exits_nearest_loop():
    source = "for i in range(6) { if i == 3 { break } print i }"
    assert execute(source) == ["0", "1", "2"]


def test_continue_skips_current_iteration():
    source = "for i in range(5) { if i == 2 { continue } print i }"
    assert execute(source) == ["0", "1", "3", "4"]


def test_nested_loop_break_only_exits_inner_loop():
    source = "for i in [1, 2] { for j in [7, 8] { print j break } print i }"
    assert execute(source) == ["7", "1", "7", "2"]


def test_break_outside_loop_is_error():
    with pytest.raises(AHMDevError):
        execute("break")


def test_continue_outside_loop_is_error():
    with pytest.raises(AHMDevError):
        execute("continue")


def test_loop_control_cannot_escape_called_function():
    source = "fn stop() { break } for i in [1] { stop() }"
    with pytest.raises(AHMDevError):
        execute(source)


def test_for_loop_rejects_non_iterable_values():
    with pytest.raises(AHMDevError):
        execute("for item in 42 { print item }")


def test_array_index_and_negative_index():
    assert execute("let a = [10, 20, 30]\nprint a[0]\nprint a[-1]") == ["10", "30"]


def test_array_index_assignment():
    assert execute("let a = [1, 2]\na[1] = 9\nprint a") == ["[1, 9]"]


def test_dictionary_literal_and_access():
    source = 'let user = {"name": "Amir", "age": 20}\nprint user["name"]\nprint user["age"]'
    assert execute(source) == ["Amir", "20"]


def test_dictionary_assignment_and_helpers():
    source = 'let user = {"name": "Amir"}\nuser["age"] = 20\nprint has(user, "age")\nprint keys(user)\nprint values(user)'
    assert execute(source) == ["true", "[name, age]", "[Amir, 20]"]


def test_array_mutation_helpers():
    source = "let a = [1, 2]\npush(a, 3)\nprint pop(a)\nprint a"
    assert execute(source) == ["3", "[1, 2]"]


def test_dictionary_type():
    assert execute('print type({"x": 1})') == ["dictionary"]


def test_duplicate_dictionary_keys_are_rejected():
    with pytest.raises(AHMDevError):
        execute('let d = {"x": 1, "x": 2}')


def test_invalid_string_index_is_reported():
    with pytest.raises(AHMDevError):
        execute('print "abc"["bad"]')


def test_assignment_to_non_indexable_is_reported():
    with pytest.raises(AHMDevError):
        execute('let s = "abc"\ns[0] = "x"')


def test_persian_standard_library_aliases():
    source = "بگذار داده = [2, 4, 6]\nچاپ طول(داده)\nچاپ جمع(داده)\nچاپ کمینه(داده)\nچاپ بیشینه(داده)"
    assert execute(source) == ["3", "12", "2", "6"]


def test_dictionary_iteration_yields_keys():
    source = 'برای کلید در {"a": 1, "b": 2} { چاپ کلید }'
    assert execute(source) == ["a", "b"]


def test_dictionary_capacity_is_enforced_on_assignment():
    vm = Interpreter(output=lambda _: None)
    vm.MAX_COLLECTION_SIZE = 1
    with pytest.raises(AHMDevError):
        vm.run('let d = {"a": 1}\nd["b"] = 2')
