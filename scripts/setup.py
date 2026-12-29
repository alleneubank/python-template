"""Rename the template to a new project: uv run scripts/setup.py <project-name>."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_NAME = "python-template"


def main() -> None:
    match sys.argv[1:]:
        case [name] if re.fullmatch(r"[a-z][a-z0-9]*([-_][a-z0-9]+)*", name):
            pass
        case _:
            sys.exit("usage: uv run scripts/setup.py <project-name>  (lowercase letters, digits, - and _)")

    # The first mention is the project name in pyproject.toml and the title in the documents.
    for file in ("pyproject.toml", "README.md", "CLAUDE.md"):
        path = ROOT / file
        path.write_text(path.read_text().replace(TEMPLATE_NAME, name, count=1))

    print(f"Renamed {TEMPLATE_NAME} to {name}.")


if __name__ == "__main__":
    main()
