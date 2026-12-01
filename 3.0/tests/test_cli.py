from ahmdev.cli import main, read_source


def test_read_source_accepts_official_lowercase_suffix(tmp_path):
    source = tmp_path / "hello.ahmdev"
    source.write_text('چاپ "سلام"\n', encoding="utf-8")
    assert read_source(source) == 'چاپ "سلام"\n'


def test_read_source_rejects_unrelated_suffix(tmp_path):
    source = tmp_path / "hello.txt"
    source.write_text('چاپ "سلام"\n', encoding="utf-8")
    try:
        read_source(source)
    except Exception as error:
        assert ".ahmdev" in str(error)
    else:
        raise AssertionError("non-AHMDev source suffix was accepted")


def test_cli_run_accepts_official_lowercase_suffix(tmp_path, capsys):
    source = tmp_path / "hello.ahmdev"
    source.write_text('چاپ "hello"\n', encoding="utf-8")
    assert main(["run", str(source)]) == 0
    assert "hello" in capsys.readouterr().out


def test_cli_compile_and_bytecode_run(tmp_path, capsys):
    source = tmp_path / "hello.ahmdev"
    source.write_text('چاپ "compiled"\n', encoding="utf-8")

    assert main(["compile", str(source)]) == 0
    bytecode = source.with_suffix(".ahmbc")
    assert bytecode.is_file()
    assert "Bytecode" in capsys.readouterr().out

    assert main(["bytecode-run", str(bytecode)]) == 0
    assert "compiled" in capsys.readouterr().out


def test_cli_compile_respects_output_path(tmp_path, capsys):
    source = tmp_path / "hello.ahmdev"
    output = tmp_path / "custom.ahmbc"
    source.write_text("چاپ 42\n", encoding="utf-8")
    assert main(["compile", str(source), "--output", str(output)]) == 0
    assert output.is_file()
