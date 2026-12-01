from ahmdev.debugger import Debugger, DebuggerExit
from ahmdev.runtime import Interpreter


def test_debugger_steps_statements_and_can_continue():
    commands = iter(["s", "c"])
    debug_output = []
    program_output = []
    debugger = Debugger(input_fn=lambda _: next(commands), output=debug_output.append)
    Interpreter(output=program_output.append, trace_hook=debugger.trace).run(
        "let value = 7\nprint value\n"
    )
    assert program_output == ["7"]
    assert any("line 1: let" in item for item in debug_output)
    assert any("line 2: print" in item for item in debug_output)


def test_debugger_breakpoint_and_variable_inspection():
    commands = iter(["b 2", "c", "p value", "c"])
    debug_output = []
    program_output = []
    debugger = Debugger(input_fn=lambda _: next(commands), output=debug_output.append)
    Interpreter(output=program_output.append, trace_hook=debugger.trace).run(
        "let value = 42\nprint value\n"
    )
    assert "Breakpoint set at line 2" in debug_output
    assert "value = 42" in debug_output
    assert program_output == ["42"]


def test_debugger_quit_stops_execution():
    commands = iter(["q"])
    debugger = Debugger(input_fn=lambda _: next(commands), output=lambda _: None)
    program_output = []
    vm = Interpreter(output=program_output.append, trace_hook=debugger.trace)
    try:
        vm.run("print 1\n")
    except DebuggerExit:
        pass
    else:
        raise AssertionError("DebuggerExit was not raised")
    assert program_output == []
