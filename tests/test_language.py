import pytest
from ahmdev.runtime import Interpreter
from ahmdev.errors import AHMDevError

def execute(source):
    output = []
    Interpreter(output=output.append).run(source)
    return output

def test_persian_and_english():
    assert execute('let نام = "دنیا"\nprint "سلام " + نام\nprint "Hello"') == ["سلام دنیا", "Hello"]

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
