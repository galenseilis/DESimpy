# Contributing to DESimpy

Thanks for taking the time to contribute.

## Development setup

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/galenseilis/DESimpy.git
cd DESimpy
uv sync --extra dev
```

To build the documentation locally, install the docs extra and build it the
same way CI does:

```bash
uv sync --extra docs
uv run mkdocs serve
```

## Before opening a pull request

```bash
uv run ruff format --check src tests
uv run pytest
uv run mkdocs build --strict   # if you changed docs/
```

- Keep a pull request to one logical change.
- Add or update tests for behaviour changes; the new test should fail without
  your change.
- Update the documentation under `docs/` when you change public behaviour.
- Describe the problem and the fix in the pull request body, and link the issue
  it closes.

## Reporting bugs

Use the bug report template and include a small reproducer, the DESimpy
version, and your Python version. Usage questions and design ideas are welcome
in [Discussions](https://github.com/galenseilis/DESimpy/discussions).
