"""Project scaffolding helpers for AHMDev."""
from pathlib import Path


def create_project(directory):
    """Create a minimal, bilingual AHMDev project without overwriting files."""
    target = Path(directory).expanduser()
    if target.exists():
        if not target.is_dir():
            raise FileExistsError(f"مسیر مقصد پوشه نیست: {target}")
        if any(target.iterdir()):
            raise FileExistsError(f"پوشهٔ مقصد خالی نیست: {target}")
    else:
        target.mkdir(parents=True)

    project_name = target.name or "ahmdev-project"
    files = {
        "ahmdev.toml": (
            "[project]\n"
            f'name = "{project_name}"\n'
            'version = "0.1.0"\n'
            'entry = "src/main.ahmdev"\n'
            'language = "fa-IR+en"\n'
        ),
        "src/main.ahmdev": (
            '# نقطهٔ شروع برنامه / Program entry point\n'
            'بگذار نام = "جهان"\n'
            'چاپ "سلام " + نام\n'
        ),
        "README.md": (
            f"# {project_name}\n\n"
            "پروژهٔ ساخته‌شده با AHMDev 3.0.\n\n"
            "## اجرا / Run\n\n"
            "```bash\n"
            "python -m pip install -e ../3.0\n"
            "ahm run src/main.ahmdev\n"
            "ahm check src/main.ahmdev\n"
            "ahm format src/main.ahmdev\n"
            "```\n"
        ),
        ".gitignore": "__pycache__/\n*.py[cod]\n.venv/\n.pytest_cache/\n",
    }
    for relative, content in files.items():
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return target
