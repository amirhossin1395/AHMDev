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


def test_expanded_math_and_statistics_library():
    assert execute("print sqrt(81)\nprint mean([2, 4, 6])\nprint clamp(12, 0, 10)") == ["9.0", "4", "10"]


def test_expanded_string_library():
    assert execute('print upper("ahm")\nprint join(["a", "b"], "-")\nprint substring("hello", 1, 4)') == ["AHM", "a-b", "ell"]


def test_expanded_collection_library():
    source = "let a = [1, 2]\nextend(a, [3, 4])\nprint unique([1, 1, 2])\nprint flatten([[1, 2], [3]])\nprint a"
    assert execute(source) == ["[1, 2]", "[1, 2, 3]", "[1, 2, 3, 4]"]


def test_dictionary_helpers():
    assert execute('let d = {"a": 1}\nset(d, "b", 2)\nprint get(d, "b")\nprint delete(d, "a")') == ["2", "1"]


def test_json_round_trip_and_hash():
    source = 'let data = json_parse("{\\"ok\\":true}")\nprint data["ok"]\nprint len(hash("abc", "sha256"))'
    assert execute(source) == ["true", "64"]


def test_base64_and_url_helpers():
    assert execute('print base64_decode(base64_encode("سلام"))\nprint url_decode(url_encode("a b"))') == ["سلام", "a b"]


def test_regex_helpers():
    assert execute('print regex_test("[0-9]+", "abc123")\nprint regex_findall("[0-9]+", "a1b22")') == ["true", "[1, 22]"]


def test_random_bounds_and_dates():
    output = execute("print random_int(3, 3)\nprint date_add_days(\"2024-01-01\", 2)")
    assert output == ["3", "2024-01-03"]


def test_persian_standard_library_expansion():
    assert execute('چاپ ریشه(49)\nچاپ بزرگ("سلام")\nچاپ امروز() == امروز()') == ["7.0", "سلام", "true"]


def test_repeat_counted_loop():
    assert execute("repeat 3 { print \"x\" }") == ["x", "x", "x"]


def test_do_while_executes_body_at_least_once():
    source = "let i = 0\ndo { i = i + 1 } while i < 3\nprint i"
    assert execute(source) == ["3"]


def test_infinite_loop_can_exit_with_break():
    assert execute("loop { print \"once\" break }") == ["once"]


def test_persian_loop_aliases():
    source = "تکرار 2 { چاپ \"سلام\" }\nانجام { چاپ \"پایان\" } تاوقتی نادرست"
    assert execute(source) == ["سلام", "سلام", "پایان"]


# Language-completeness and resource-boundary regression tests

def test_elif_and_else_if_chains():
    source = (
        "let score = 75\n"
        'if score < 50 { print "fail" } '
        'elif score < 80 { print "pass" } '
        'else { print "excellent" }'
    )
    assert execute(source) == ["pass"]
    assert execute('if false { print "a" } else if true { print "b" } else { print "c" }') == ["b"]


def test_floor_division_and_power_precedence():
    assert execute("print 7 // 2\nprint 2 ** 3 ** 2\nprint -2 ** 2\nprint 2 ** -2") == [
        "3", "512", "-4", "0.25"
    ]


def test_membership_operator_for_collections_and_strings():
    assert execute('print 2 in [1, 2, 3]\nprint "hm" in "ahmdev"\nprint "x" in {"x": 1}') == [
        "true", "true", "true"
    ]


def test_unary_plus_requires_a_number():
    assert execute("print +4") == ["4"]
    with pytest.raises(AHMDevError):
        execute('print +"4"')


def test_cyclic_collection_stringification_is_safe():
    output = []
    Interpreter(output=output.append).run("let a = []\npush(a, a)\nprint a")
    assert output == ["[[<cycle>]]"]


def test_arithmetic_collection_growth_is_limited():
    vm = Interpreter(output=lambda _: None)
    vm.MAX_COLLECTION_SIZE = 3
    with pytest.raises(AHMDevError):
        vm.run("print [1, 2] * 2")


def test_arithmetic_integer_growth_is_limited():
    vm = Interpreter(output=lambda _: None)
    vm.MAX_NUMBER_BITS = 8
    with pytest.raises(AHMDevError):
        vm.run("print 2 ** 20")


def test_source_size_limit_is_enforced():
    vm = Interpreter(output=lambda _: None)
    vm.MAX_SOURCE_LENGTH = 3
    with pytest.raises(AHMDevError):
        vm.run("print 123")


def test_input_size_is_limited():
    vm = Interpreter(output=lambda _: None, input_fn=lambda _: "x" * 10)
    vm.MAX_STRING_LENGTH = 5
    with pytest.raises(AHMDevError):
        vm.run('print input("value")')


def test_nested_loop_and_function_loop_control_boundaries():
    source = "fn f() { for x in [1, 2] { if x == 1 { continue } print x } }\nf()"
    assert execute(source) == ["2"]


def test_try_catch_finally_and_throw():
    source = (
        'let done = 0\n'
        'try { throw "bad" } catch err { print err } finally { done = 1 }\n'
        'print done'
    )
    assert execute(source) == ["bad", "1"]


def test_import_is_local_and_runs_module():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "lib.AHMDev").write_text('fn triple(x) { return x * 3 }\n', encoding="utf-8")
        main = root / "main.AHMDev"
        main.write_text('import "lib.AHMDev"\nprint triple(7)\n', encoding="utf-8")
        output = []
        Interpreter(output=output.append).run_file(main)
        assert output == ["21"]


def test_import_cannot_escape_program_directory():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        outside = root.parent / "outside.AHMDev"
        outside.write_text('print "no"\n', encoding="utf-8")
        main = root / "main.AHMDev"
        main.write_text(f'import "{outside.as_posix()}"\n', encoding="utf-8")
        with pytest.raises(AHMDevError):
            Interpreter(output=lambda _: None).run_file(main)
        outside.unlink(missing_ok=True)


# Object model regression tests (class and struct declarations).
def test_class_constructor_fields_and_bound_methods():
    source = (
        "class Person {\n"
        "  fn init(name) { this.name = name }\n"
        "  fn greet(prefix) { return prefix + this.name }\n"
        "}\n"
        "let person = Person(\"Amir\")\n"
        "print person.name\n"
        "print person.greet(\"Hello \")\n"
        "print type(person)"
    )
    assert execute(source) == ["Amir", "Hello Amir", "instance"]

def test_class_methods_can_mutate_instance_state():
    source = (
        "class Counter { fn init() { this.value = 0 } "
        "fn increment() { this.value = this.value + 1 } }\n"
        "let counter = Counter()\n"
        "counter.increment()\n"
        "counter.increment()\n"
        "print counter.value"
    )
    assert execute(source) == ["2"]

def test_struct_aliases_and_persian_object_keywords():
    source = (
        "ساختار نقطه { تابع آغاز(x, y) { این.x = x این.y = y } }\n"
        "بگذار p = نقطه(3, 4)\n"
        "چاپ p.x + p.y\n"
        "چاپ نوع(p)"
    )
    assert execute(source) == ["7", "struct"]

def test_unknown_instance_attribute_is_reported():
    with pytest.raises(AHMDevError):
        execute("class Empty {}\nlet item = Empty()\nprint item.missing")

def test_attribute_assignment_requires_an_instance():
    with pytest.raises(AHMDevError):
        execute("let value = 3\nvalue.name = 4")

def test_constructor_argument_count_is_checked():
    with pytest.raises(AHMDevError):
        execute("class One { fn init(x) {} }\nlet item = One()")

def test_class_method_argument_count_is_checked():
    with pytest.raises(AHMDevError):
        execute("class One { fn run(x) {} }\nlet item = One()\nitem.run()")


# Runtime-checked type annotations and single inheritance.
def test_typed_variables_and_function_signatures():
    source = "let age: number = 12\nfn add(a: number, b: number) -> number { return a + b }\nprint add(age, 8)"
    assert execute(source) == ["20"]

def test_persian_type_annotation_aliases():
    assert execute("بگذار نام: رشته = \"آهم\"\nتابع اندازه(متن: رشته) -> عدد { بازگردان طول(متن) }\nچاپ اندازه(نام)") == ["3"]

def test_type_annotation_rejects_wrong_variable_value():
    with pytest.raises(AHMDevError):
        execute("let count: number = \"many\"")

def test_type_annotation_rejects_wrong_parameter_and_return_values():
    with pytest.raises(AHMDevError):
        execute("fn twice(value: number) -> number { return value * 2 }\nprint twice(\"x\")")
    with pytest.raises(AHMDevError):
        execute("fn wrong() -> number { return \"x\" }\nwrong()")

def test_inheritance_uses_parent_methods_and_child_override():
    source = (
        "class Animal { fn speak() { return \"sound\" } }\n"
        "class Dog extends Animal { fn speak() { return \"woof\" } fn kind() { return \"dog\" } }\n"
        "let dog = Dog()\n"
        "print dog.speak()\n"
        "print dog.kind()"
    )
    assert execute(source) == ["woof", "dog"]

def test_inherited_constructor_initializes_child_instance():
    source = "class Base { fn init(value) { this.value = value } }\nclass Child extends Base {}\nlet child = Child(9)\nprint child.value"
    assert execute(source) == ["9"]

def test_inheritance_rejects_unknown_base_and_struct_base():
    with pytest.raises(AHMDevError):
        execute("class Child extends Missing {}")
    with pytest.raises(AHMDevError):
        execute("struct Data {}\nclass Child extends Data {}")


def test_typed_variable_reassignment_is_checked():
    with pytest.raises(AHMDevError):
        execute("let count: number = 1\ncount = \"wrong\"")

def test_typed_variable_accepts_reassignment_of_same_type():
    assert execute("let count: number = 1\ncount = 2.5\nprint count") == ["2.5"]

def test_inherited_class_is_accepted_by_parent_type_annotation():
    source = "class Animal {}\nclass Dog extends Animal {}\nlet pet: Animal = Dog()\nprint type(pet)"
    assert execute(source) == ["instance"]

def test_parent_instance_is_rejected_by_child_type_annotation():
    with pytest.raises(AHMDevError):
        execute("class Animal {}\nclass Dog extends Animal {}\nlet pet: Dog = Animal()")


def test_object_model_example_runs_end_to_end():
    from pathlib import Path
    output = []
    example = Path(__file__).parent.parent / "examples" / "object_model.AHMDev"
    Interpreter(output=output.append).run_file(example)
    assert output == ["Woof: Rex", "instance"]


# AHMDev 2.18: isolated, aliased module imports.
def test_namespaced_module_import_keeps_exports_under_alias():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "mathlib.AHMDev").write_text(
            "let hidden = 99\nfn square(x) { return x * x }\n", encoding="utf-8"
        )
        main = root / "main.AHMDev"
        main.write_text(
            'import "mathlib.AHMDev" as mathlib\n'
            'print mathlib.square(9)\n'
            'print type(mathlib)\n',
            encoding="utf-8",
        )
        output = []
        vm = Interpreter(output=output.append)
        vm.run_file(main)
        assert output == ["81", "module"]
        assert "square" not in vm.globals
        assert "hidden" not in vm.globals


def test_persian_module_alias_keyword():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "tools.AHMDev").write_text(
            "تابع دوبرابر(x) { بازگردان x * 2 }\n", encoding="utf-8"
        )
        main = root / "main.AHMDev"
        main.write_text(
            'وارد "tools.AHMDev" به_عنوان ابزار\nچاپ ابزار.دوبرابر(12)\n',
            encoding="utf-8",
        )
        output = []
        Interpreter(output=output.append).run_file(main)
        assert output == ["24"]


def test_namespaced_module_is_cached_and_runs_once():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "counter.AHMDev").write_text(
            'چاپ "loaded"\nتابع value() { بازگردان 7 }\n', encoding="utf-8"
        )
        main = root / "main.AHMDev"
        main.write_text(
            'import "counter.AHMDev" as first\n'
            'import "counter.AHMDev" as second\n'
            'چاپ first.value() + second.value()\n',
            encoding="utf-8",
        )
        output = []
        Interpreter(output=output.append).run_file(main)
        assert output == ["loaded", "14"]


def test_module_alias_collision_is_rejected():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "lib.AHMDev").write_text("fn value() { return 1 }\n", encoding="utf-8")
        main = root / "main.AHMDev"
        main.write_text('let lib = 1\nimport "lib.AHMDev" as lib\n', encoding="utf-8")
        with pytest.raises(AHMDevError):
            Interpreter(output=lambda _: None).run_file(main)


def test_nested_module_import_cannot_escape_original_project_root():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        root = base / "project"
        sub = root / "sub"
        sub.mkdir(parents=True)
        (base / "outside.AHMDev").write_text('print "escaped"\n', encoding="utf-8")
        (sub / "inner.AHMDev").write_text(
            'import "../../outside.AHMDev" as outside\n', encoding="utf-8"
        )
        main = root / "main.AHMDev"
        main.write_text('import "sub/inner.AHMDev" as inner\n', encoding="utf-8")
        with pytest.raises(AHMDevError):
            Interpreter(output=lambda _: None).run_file(main)


def test_nested_namespaced_imports_resolve_from_importing_module():
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        sub = root / "sub"
        sub.mkdir()
        (sub / "math.AHMDev").write_text(
            "fn double(x) { return x * 2 }\\n", encoding="utf-8"
        )
        (sub / "tools.AHMDev").write_text(
            'import "math.AHMDev" as math\\n'
            "fn quadruple(x) { return math.double(math.double(x)) }\\n",
            encoding="utf-8",
        )
        main = root / "main.AHMDev"
        main.write_text(
            'import "sub/tools.AHMDev" as tools\\n'
            "print tools.quadruple(5)\\n",
            encoding="utf-8",
        )
        output = []
        Interpreter(output=output.append).run_file(main)
        assert output == ["20"]


def test_circular_namespaced_imports_are_rejected():
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "first.AHMDev").write_text(
            'import "second.AHMDev" as second\\n'
            "fn first_value() { return 1 }\\n",
            encoding="utf-8",
        )
        (root / "second.AHMDev").write_text(
            'import "first.AHMDev" as first\\n'
            "fn second_value() { return 2 }\\n",
            encoding="utf-8",
        )
        main = root / "main.AHMDev"
        main.write_text('import "first.AHMDev" as first\\n', encoding="utf-8")
        with pytest.raises(AHMDevError, match="چرخهٔ import"):
            Interpreter(output=lambda _: None).run_file(main)


def test_namespaced_module_functions_keep_private_module_scope():
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "config.AHMDev").write_text(
            "let private_value = 40\\n"
            "fn read_value() { return private_value + 2 }\\n",
            encoding="utf-8",
        )
        main = root / "main.AHMDev"
        main.write_text(
            'import "config.AHMDev" as config\\n'
            "print config.read_value()\\n",
            encoding="utf-8",
        )
        output = []
        Interpreter(output=output.append).run_file(main)
        assert output == ["42"]
