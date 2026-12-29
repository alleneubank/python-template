# python-template

Python monorepo using uv workspaces with the Astral toolchain (uv, ruff, ty).

## Commands

```bash
mise install --locked    # install uv, lefthook, jq and ripgrep
uv sync                  # install Python and all workspace dependencies
mise run check           # lockfile, lint, format, types, tests, build; the same as CI
uv run ruff check .      # lint
uv run ruff format .     # format
uv run ty check          # type check
uv run pytest            # run all tests
uv run example           # run the example app
```

## Layout

```
apps/           # applications (executables, services)
  example/      # example app, imports from packages/utils
packages/       # libraries (shared code)
  core/         # exports VERSION
  utils/        # depends on core
```

Each workspace member has its own `pyproject.toml`, a `src/<name>/` directory, a `tests/` directory
when it has tests, and `uv_build` as its build backend.

## Where versions live

| File | Pins |
|------|------|
| `.python-version`, `requires-python` in each `pyproject.toml` | Python; ruff and ty read `requires-python` |
| `mise.toml`, `mise.lock` | uv, lefthook, jq, ripgrep |
| `uv.lock` | ruff, ty, pytest and every other Python package |
| `.github/workflows/` | GitHub Actions, by commit |

The weekly job (`.github/workflows/update-deps.yml`) updates `mise.toml`, `mise.lock` and `uv.lock`.
Python's minor version and the GitHub Actions are changed by hand.

## Conventions

- Type hints on all function signatures
- `frozen=True` dataclasses for data models
- Raise descriptive exceptions for unhandled cases
- Test files are named `test_<package>.py`; pytest needs each name to be unique in the workspace
- ruff's settings are in the root `pyproject.toml` and apply to every member

## Adding a package

```bash
uv init --lib packages/<name>
uv add --dev --workspace <name>              # installs it in the root environment
uv add --package <dependent> <name>          # for each member that imports it
```

Put its tests in `packages/<name>/tests/`.

## Adding an app

```bash
uv init --package apps/<name>
uv add --dev --workspace <name>
uv add --package <name> <dependency>         # for each library it imports
uv run <name>
```
