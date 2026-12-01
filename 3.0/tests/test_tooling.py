from pathlib import Path

import pytest

from ahmdev.formatter import format_source
from ahmdev.project import create_project


def test_formatter_indents_nested_blocks_and_is_idempotent():
    source = 'if true {\nprint "outer"\nif true {\nprint "inner"\n}\n}\n'
    expected = 'if true {\n    print "outer"\n    if true {\n        print "inner"\n    }\n}\n'
    assert format_source(source) == expected
    assert format_source(expected) == expected


def test_formatter_ignores_braces_inside_strings_and_comments():
    source = 'if true {\nprint "}" # { ignored in comment\n}\n'
    expected = 'if true {\n    print "}" # { ignored in comment\n}\n'
    assert format_source(source) == expected


def test_formatter_preserves_blank_lines_and_final_newline():
    assert format_source('if true {\n\nprint 1\n}') == 'if true {\n\n    print 1\n}'


def test_formatter_rejects_invalid_indent_width():
    with pytest.raises(ValueError):
        format_source("print 1", indent_width=0)


def test_create_project_generates_expected_layout(tmp_path):
    project = create_project(tmp_path / "demo")
    assert (project / "ahmdev.toml").is_file()
    assert (project / "src" / "main.AHMDev").is_file()
    assert (project / "README.md").is_file()
    assert "چاپ" in (project / "src" / "main.AHMDev").read_text(encoding="utf-8")


def test_create_project_refuses_to_overwrite_nonempty_directory(tmp_path):
    project = tmp_path / "existing"
    project.mkdir()
    (project / "keep.txt").write_text("keep", encoding="utf-8")
    with pytest.raises(FileExistsError):
        create_project(project)
    assert (project / "keep.txt").read_text(encoding="utf-8") == "keep"


def test_create_project_accepts_existing_empty_directory(tmp_path):
    project = tmp_path / "empty"
    project.mkdir()
    create_project(project)
    assert (project / "src" / "main.AHMDev").exists()
