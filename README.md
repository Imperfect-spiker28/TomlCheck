# TomlCheck

Zero-dependency TOML syntax, PEP 621 `pyproject.toml` metadata, and readme-target validator for CI/CD.

## Rules
- `TC001`: Validates TOML syntax via Python's `tomllib` with line/column errors.
- `TC002`: Checks `[build-system]` and PEP 621 `[project]` fields (`name`, `version`, `requires-python`).
- `TC003`: Verifies `project.license` and checks that `project.readme` exists on disk.

## Quick Start

```bash
pip install -e .
tomlcheck check pyproject.toml --format text
tomlcheck check pyproject.toml --strict --format json
```
