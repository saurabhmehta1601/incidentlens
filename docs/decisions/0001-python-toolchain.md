# ADR-0001 — Python Version and Dependency Management

## Metadata

| Attribute | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-05 |
| Milestone | M00 |
| Decision Maker | Saurabh Mehta |
| Related ADRs | None |

## 1. Context

IncidentLens requires a reproducible Python development environment before AI engineering work begins (M01+). The repository needs a pinned Python version and a dependency management workflow that supports virtual environments, lockfiles, and later addition of application and development dependencies.

No application runtime dependencies are required yet. The immediate need is a minimal, maintainable toolchain for local development, testing, and incremental dependency growth.

## 2. Decision Drivers

- Simplicity for a solo developer.
- Reproducible environments across machines.
- Fast dependency resolution and virtual environment creation.
- Compatibility with the proposed FastAPI / Pydantic stack.
- Low operational overhead during early milestones.
- Learning objectives (understand the toolchain without unnecessary ceremony).

## 3. Alternatives Considered

### Option A — uv + Python 3.12

**Description**

Use `uv` to manage the project (`pyproject.toml`, lockfile, virtual environment) and pin Python 3.12.

**Advantages**

- Fast install and lockfile generation.
- Built-in virtual environment management.
- Already installed on the development machine.
- Compatible with standard `pyproject.toml` workflows.

**Disadvantages**

- Newer tool than Poetry or plain pip; fewer long-standing team conventions in some organizations.
- Requires documenting `uv`-specific commands for contributors.

### Option B — Poetry + Python 3.12

**Description**

Use Poetry for dependency and virtual environment management with Python 3.12.

**Advantages**

- Mature ecosystem and widely documented workflows.
- Strong packaging and dependency group support.

**Disadvantages**

- Heavier workflow for a solo learning project at M00.
- Slower dependency resolution compared with `uv`.
- Not currently installed on the development machine.

### Option C — pip + venv + requirements files + Python 3.12

**Description**

Use the standard library `venv` module with pip and `requirements.txt` / `requirements-dev.txt`.

**Advantages**

- Minimal tooling; universally understood.
- No additional package manager required.

**Disadvantages**

- More manual lock and sync discipline.
- Weaker ergonomics for dependency groups and reproducible installs as the project grows.
- Easy to drift between developer environments without careful process.

## 4. Comparison

| Criteria | uv + 3.12 | Poetry + 3.12 | pip + venv + 3.12 |
|---|---|---|---|
| Simplicity | High for day-to-day use | Moderate | High initially, lower as project grows |
| Reproducibility | Strong (lockfile) | Strong (lockfile) | Manual / process-dependent |
| Performance | Excellent | Adequate | Adequate |
| Operational complexity | Low | Moderate | Low tooling, higher process burden |
| Fit for incremental growth | Strong | Strong | Adequate |

## 5. Decision

Use **Python 3.12** as the project Python version and **`uv`** as the dependency and virtual environment manager.

Project metadata and dependencies will live in `pyproject.toml`, with a `uv.lock` lockfile committed once dependencies exist. Application and infrastructure packages will be added only when required by the active milestone.

## 6. Rationale

Python 3.12 is already available on the development machine (asdf-managed 3.12.13), is current and well supported, and is suitable for the planned FastAPI stack.

`uv` is already installed, produces reproducible lockfiles, creates virtual environments quickly, and keeps early-milestone setup lightweight compared with Poetry. pip + venv remains viable but would require more manual process to stay reproducible as dependencies grow.

## 7. Consequences

### Positive Consequences

- Fast, reproducible local environment setup.
- Clear project standard for adding dependencies later.
- Aligns with existing local tooling.

### Negative Consequences

- Contributors must have `uv` (or follow documented install steps).
- Team documentation should use `uv` commands rather than Poetry/pip-only workflows.

### Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Contributor unfamiliar with `uv` | Document common commands in README when the environment is ready |
| Tooling changes over time | Revisit if `uv` becomes unavailable or unsuitable; `pyproject.toml` remains portable |

## 8. Implementation Impact

- Repository root: `pyproject.toml`, `.python-version`, `.venv/` (gitignored), future `uv.lock`.
- Development workflow: install, sync, run, and test via `uv`.
- Documentation: progress tracker and eventual README setup notes.
- No application, database, or message-broker dependencies introduced by this decision.

## 9. Validation Strategy

- Create the project with `uv` and pin Python 3.12.
- Confirm the virtual environment uses Python 3.12.
- Later in M00: run a basic automated test successfully inside the environment.

## 10. Reconsideration Conditions

- `uv` cannot reliably support required packaging or CI workflows.
- A contributor or deployment constraint mandates Poetry or another tool.
- A different Python minor version becomes necessary for dependency compatibility.

## 11. References

- `docs/roadmap.md` — M00 completion criteria
- `docs/architecture.md` — proposed Python / FastAPI stack
- [uv documentation](https://docs.astral.sh/uv/)
