import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
VSCODE = ROOT / "editors" / "vscode"


def test_vscode_extension_metadata_is_valid():
    package = json.loads((VSCODE / "package.json").read_text(encoding="utf-8"))
    assert package["name"] == "ahmdev-language"
    language = package["contributes"]["languages"][0]
    assert ".AHMDev" in language["extensions"]


def test_vscode_language_configuration_is_valid():
    config = json.loads((VSCODE / "language-configuration.json").read_text(encoding="utf-8"))
    assert config["comments"]["lineComment"] == "#"
    assert ["{", "}"] in config["brackets"]


def test_vscode_textmate_grammar_is_valid():
    grammar = json.loads((VSCODE / "syntaxes" / "ahmdev.tmLanguage.json").read_text(encoding="utf-8"))
    assert grammar["scopeName"] == "source.ahmdev"
    assert "keywords" in grammar["repository"]
