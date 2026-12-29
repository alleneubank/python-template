# python-template

Python monorepo template with the [Astral](https://astral.sh/) toolchain. Every Monday a GitHub
Actions job updates the tools and packages, runs every check, and commits the result to `main`.

## Stack

- **[uv](https://docs.astral.sh/uv/)**: Python itself, packages, workspaces, builds
- **[ruff](https://docs.astral.sh/ruff/)**: linter and formatter
- **[ty](https://docs.astral.sh/ty/)**: type checker
- **[pytest](https://docs.pytest.org/)**: test runner
- **[lefthook](https://github.com/evilmartians/lefthook)**: Git hooks
- **[mise](https://mise.jdx.dev/)**: installs uv, lefthook, jq and ripgrep at the versions in
  `mise.toml`, with checksums in `mise.lock`

## Start a project

Install [mise](https://mise.jdx.dev/getting-started.html) and
[activate it in your shell](https://mise.jdx.dev/getting-started.html#activate-mise), so the tools
are on `PATH` inside the project. If you use direnv instead, run `direnv allow` after
`mise install --locked` below.

Create the repository with the [GitHub CLI](https://cli.github.com/), or click **Use this template**
on GitHub and clone the result:

```bash
gh repo create my-project --template alleneubank/python-template --public --clone
cd my-project
```

Then set it up:

```bash
mise trust
mise install --locked
uv run scripts/setup.py my-project   # renames the project
uv sync                              # installs Python and the packages
lefthook install                     # turns on the Git hooks
mise run check
```

Delete `scripts/setup.py` and this section, and commit. `LICENSE` names the template's author, and
the `license` field in each `pyproject.toml` says MIT; change both if your project differs.

## Development

```bash
mise run check          # everything below except format and example, as CI runs it

uv run ruff check .     # lint
uv run ruff format .    # format
uv run ty check         # type check
uv run pytest           # test
uv build --all-packages # build every package into dist/
uv run example          # run the example app
```

The pre-commit hook lints, checks the format, and type checks. The pre-push hook runs
`mise run check`.

See [AGENTS.md](AGENTS.md) for the layout, the conventions, and how to add a package or an app.

## License

MIT
