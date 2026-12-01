from pathlib import Path
import json
import pytest

from ahmdev.bytecode import compile_source, save_bytecode, load_bytecode, BytecodeError
from ahmdev.vm import BytecodeVM


def run(source):
    output = []
    code = compile_source(source)
    BytecodeVM(output=output.append).run(code)
    return output


def test_bytecode_arithmetic_arrays_and_builtins():
    assert run('let nums = [2, 3, 4]\nprint sum(nums) + nums[0] * 5') == ["19"]


def test_bytecode_persian_source_and_function():
    source = 'تابع دوبرابر(عدد) { بازگردان عدد * 2 }\nچاپ دوبرابر(21)'
    assert run(source) == ["42"]


def test_bytecode_if_while_and_break():
    source = 'let n = 0\nwhile n < 10 { n = n + 1 if n == 4 { break } }\nprint n'
    assert run(source) == ["4"]


def test_bytecode_for_repeat_and_continue():
    source = 'let total = 0\nبرای x در [1,2,3,4] { اگر x == 3 { ادامه } total = total + x }\nتکرار 2 { total = total + 10 }\nچاپ total'
    assert run(source) == ["28"]


def test_bytecode_short_circuit():
    assert run('let x = 0\nprint false and (1 / 0)\nprint true or (1 / 0)') == ["false", "true"]


def test_bytecode_file_roundtrip(tmp_path):
    path = tmp_path / "program.ahmbc"
    save_bytecode(compile_source('print "compiled"'), path)
    assert run('print "compiled"') == ["compiled"]
    output = []
    BytecodeVM(output=output.append).run_file(path)
    assert output == ["compiled"]


def test_bytecode_rejects_tampered_jump(tmp_path):
    path = tmp_path / "bad.ahmbc"
    path.write_text(json.dumps({"format":"AHMDev-Bytecode","version":1,"code":{"name":"bad","params":[],"instructions":[{"op":"JUMP","arg":999,"line":1}]}}))
    with pytest.raises(BytecodeError):
        load_bytecode(path)


def test_bytecode_step_limit():
    code = compile_source('loop { }')
    with pytest.raises(Exception, match="سقف تعداد دستورهای اجراشده"):
        BytecodeVM(output=lambda _: None, max_steps=30).run(code)


def test_bytecode_index_assignment():
    assert run('let xs = [1,2]\nxs[0] = 9\nprint xs[0]') == ["9"]


def test_bytecode_function_reads_current_outer_scope():
    source = 'let base = 5\nfn plus(x) { return x + base }\nbase = 8\nprint plus(2)'
    assert run(source) == ["10"]
