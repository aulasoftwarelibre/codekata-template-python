# Code Kata Python Template

This is the code kata template for python created by [Aula de Software Libre de la Universidad de Córdoba](https://www.uco.es/aulasoftwarelibre/)

You can use this repository as a template or open it directly by clicking here:

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/aulasoftwarelibre/codekata-template-python)

Codespaces installs all dependencies automatically. If you prefer to install locally, follow these steps.

## Local installation

You need [mise](https://mise.jdx.dev/), which installs the [uv](https://docs.astral.sh/uv/) and Lefthook versions pinned in `mise.toml`. uv then downloads the right Python version. [Install mise and activate it in your shell](https://mise.jdx.dev/getting-started.html), then run in the project folder:

    mise trust
    mise install
    mise run setup

After that you will be ready to code.

## Start a kata

Commit your work first, then pick a kata from the [catalog](https://github.com/aulasoftwarelibre/codekata-catalog):

    mise run kata                       # choose from a menu
    mise run kata fizzbuzz              # start a kata
    mise run kata bowling baby-steps    # add one or more constraints

Each kata gets its own branch, created from `main`, with the instructions in `KATA.md`. Use `git switch` to go back to a previous one.

The instructions are in Spanish if your system is, and in English otherwise. Set `CODEKATA_LANG` to `en` or `es` to choose.

## Commands

| Command | What it does |
| --- | --- |
| `mise run test` | Runs the tests in watch mode |
| `mise run test:ci` | Runs the tests once |
| `mise run check` | Checks format, lint rules and types without changing anything |
| `mise run fix` | Fixes format and lint issues automatically |
| `mise run all` | Runs `fix` and then the tests once |
| `mise run ci` | Runs `check` and then the tests once (the same checks as GitHub Actions) |

## Editor

Install the recommended extensions (VS Code suggests them when you open the project). The Testing panel lets you run and debug tests from the editor, and **Run Tests with Coverage** shows which lines they cover.

## Conventions

- Code lives in `src/kata/` and tests in `tests/`, in files named `test_*.py`.
- Tests use [pytest](https://docs.pytest.org/). Use `@pytest.mark.parametrize` to check several examples with the same test.
- Linting and formatting use [Ruff](https://docs.astral.sh/ruff/), and type checking uses [mypy](https://mypy.readthedocs.io/) in strict mode. A `pre-commit` hook (Lefthook) fixes and formats the Python files you commit.
