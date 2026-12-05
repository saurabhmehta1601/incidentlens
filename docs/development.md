# IncidentLens — Development Setup

This document describes the local development toolchain: what each tool is for, how it is configured, and the commands used day to day.

It reflects the **current** repository setup. Application runtime dependencies (FastAPI, databases, LLM SDKs) are added only when a milestone requires them — see `docs/roadmap.md` and ADR-0001.

## 1. Prerequisites

| Tool | Purpose | Notes |
|---|---|---|
| Git | Version control | Commit and push hooks after `pre-commit install` (see §2) |
| [uv](https://docs.astral.sh/uv/) | Python installs, virtualenvs, lockfile sync | Decision: ADR-0001; must be on `PATH` for the pytest push hook |
| Python 3.12 | Runtime for the project | Pinned in `.python-version` |

Install `uv` if needed: https://docs.astral.sh/uv/getting-started/installation/

## 2. First-Time Setup

From the repository root:

```bash
# Create/sync the virtual environment and install dependency groups (including dev)
uv sync --group dev

# Install commit hooks (Ruff, Pyright) and the push hook (pytest)
uv run pre-commit install --hook-type pre-commit --hook-type pre-push
```

`pre-commit install` alone only wires the `pre-commit` stage. The project also uses a `pre-push` hook, so both hook types must be installed.

Copy environment variables when you need them (required starting M01 for LLM keys):

```bash
cp .env.example .env
# Edit .env locally — never commit .env
```

## 3. Tool Map

| Tool | Use case | Config | How it runs |
|---|---|---|---|
| **uv** | Dependency and venv management; run project commands | `pyproject.toml`, `uv.lock`, `.python-version` | `uv sync`, `uv run …` |
| **Ruff** | Lint (style, bugs, imports) and format Python | `[tool.ruff]` in `pyproject.toml` | Manually or via pre-commit (commit) |
| **Pyright** | Static type checking | `[tool.pyright]` in `pyproject.toml` | Via pre-commit (commit); optionally the editor |
| **pytest** | Automated tests | `[tool.pytest.ini_options]` in `pyproject.toml` | `uv run pytest`; also via pre-push hook |
| **pre-commit** | Quality gates on Git commit and push | `.pre-commit-config.yaml` | `pre-commit` and `pre-push` Git hooks |

Experimental learning code lives under `learning/`. Production application code will grow under future package layouts as milestones require — keep experiments out of production paths.

## 4. Dependency Management (uv)

- **Project metadata and deps:** `pyproject.toml`
- **Locked versions:** `uv.lock` (committed)
- **Local venv:** `.venv/` (gitignored)
- **Dev-only tools:** `dependency-groups.dev` (pre-commit, pytest, ruff)

Common commands:

```bash
uv sync --group dev          # install/update env from the lockfile
uv add <package>             # add a runtime dependency
uv add --dev <package>       # add a development dependency
uv run <command>             # run a command inside the project venv
uv run python main.py        # example: run the placeholder entrypoint
```

Do not commit secrets or a populated `.env`. Use `.env.example` as the template for required variable names.

## 5. Lint and Format (Ruff)

Ruff replaces the usual flake8 + isort + black combo for this project.

| Setting | Value |
|---|---|
| Target | Python 3.12 |
| Line length | 88 |
| Lint rules | `E`, `F`, `I`, `UP`, `B` |
| Format quote style | double |

Manual usage:

```bash
uv run ruff check .
uv run ruff check . --fix
uv run ruff format .
```

On commit, pre-commit runs `ruff` (with `--fix`) and `ruff-format` on staged Python files. The hook revision is pinned to match the project Ruff version (`v0.17.6`).

## 6. Type Checking (Pyright)

Pyright catches type mismatches and many incorrect call patterns before runtime.

Current mode is **`basic`** — useful early without blocking learning exercises. Tighten to `standard` or `strict` later when the application package is established.

Configured in `pyproject.toml`:

- `pythonVersion = "3.12"`
- Project venv: `.venv`
- Includes: `learning/`, `tests/`, `main.py`

Manual check (same engine as the hook, via the pre-commit environment after first install):

```bash
uv run pre-commit run pyright --all-files
```

Editor tip: point the Pyright / Pylance language server at this workspace’s `.venv` so IDE diagnostics match the hook.

## 7. Tests (pytest)

```bash
uv run pytest
uv run pytest -v
```

Tests live under `tests/`. `pythonpath` includes the repo root so local modules resolve during collection.

On `git push`, the pre-push hook also runs `uv run pytest` so the project virtualenv is used (not a random system `pytest`).

## 8. Pre-commit Hooks

**Why:** Manual lint/format/type/test checks are easy to skip. Hooks enforce a minimum bar so broken style, type errors, or failing tests do not land unnoticed.

**Config file:** `.pre-commit-config.yaml` (leading dot required — Git’s installed hook looks for this exact name).

| Hook | Stage | What it does |
|---|---|---|
| `ruff` | `pre-commit` | Lint; auto-fixes where safe (`--fix`) |
| `ruff-format` | `pre-commit` | Format Python sources |
| `pyright` | `pre-commit` | Type-check configured paths |
| `pytest` | `pre-push` | Run the test suite via `uv run pytest` |

Install once per clone (both stages):

```bash
uv run pre-commit install --hook-type pre-commit --hook-type pre-push
```

Useful commands:

```bash
# Commit-stage hooks on the entire repo
uv run pre-commit run --all-files

# Push-stage hooks (includes pytest)
uv run pre-commit run --all-files --hook-stage pre-push

# Run a single hook
uv run pre-commit run ruff --all-files
uv run pre-commit run ruff-format --all-files
uv run pre-commit run pyright --all-files
uv run pre-commit run pytest --all-files --hook-stage pre-push
```

If a commit-stage hook modifies files (for example Ruff `--fix` or format), stage the changes and commit again.

To skip hooks in an emergency only (not routine practice):

```bash
git commit --no-verify
git push --no-verify
```

## 9. Environment Variables

| File | Role |
|---|---|
| `.env.example` | Committed template of variable names |
| `.env` | Local secrets and overrides (gitignored) |

Variables currently documented in `.env.example`:

- `APP_ENV`, `LOG_LEVEL`
- `LLM_PROVIDER`, `LLM_API_KEY`, `LLM_MODEL` (populate when starting M01)

Never hardcode API keys in source or commit `.env`.

## 10. Suggested Daily Workflow

1. `uv sync --group dev` after pulling dependency changes.
2. Implement or learn in small increments.
3. `uv run ruff check . --fix && uv run ruff format .` (optional before commit; hooks cover the same ground).
4. `uv run pytest` for behavioral checks before you push (the pre-push hook also runs this).
5. `git add` / `git commit` — pre-commit runs Ruff + Pyright on staged files.
6. `git push` — pre-push runs pytest via `uv run pytest`.
7. Update `docs/progress.md` after meaningful session work.

## 11. Related Documents

| Document | Role |
|---|---|
| `README.md` | Project overview |
| `AGENTS.md` | AI agent collaboration and methodology |
| `docs/roadmap.md` | Milestone sequence |
| `docs/progress.md` | Live development state |
| `docs/decisions/0001-python-toolchain.md` | Python 3.12 + uv decision |
| `.pre-commit-config.yaml` | Hook definitions |
| `pyproject.toml` | Dependencies and tool settings |
