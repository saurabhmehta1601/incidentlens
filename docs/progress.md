# IncidentLens — Development Progress

## 1. Purpose

This document tracks the current development and learning progress of IncidentLens.

It serves as the source of truth for:

- Current development milestone.
- Overall project completion percentage (precomputed; do not recalculate ad hoc).
- Learning progress.
- Completed practical exercises.
- Implemented functionality.
- Pending development tasks.
- Technical decisions.
- Verified test results.
- Blockers.
- Next development steps.

This document must be maintained continuously by the AI coding agent in accordance with `AGENTS.md`.

## 2. Current Development State

| Attribute | Value |
|---|---|
| Current milestone | M02 — LLM Application Development |
| Current phase | AI Engineering Foundations |
| Status | Learning |
| Current version | v0.1 (learning summarizer) |
| Last completed milestone | M01 — LLM Fundamentals |
| Next milestone | M03 — Function calling and operational integrations |
| Overall completion | **14%** |
| Known blockers | None identified |

### Current Objective

M02 started: learn reliable LLM application patterns (provider APIs/SDKs → structured outputs → validation → app) before building v0.2 Structured Incident Analyzer.

### Overall Completion (source of truth)

When the developer asks how much of the project is complete, report:

1. **Overall completion** from the table above (do not recompute from scratch).
2. Current milestone and status.
3. Completed vs total milestones (below).

Milestone weights are fixed and sum to **100%**. Credit a milestone’s full weight only when its status is **Completed**. Do not award partial percentage inside an in-progress milestone unless this section is explicitly updated.

| ID | Milestone | Weight | Cumulative after completion | Status |
|---|---|---|---|---|
| M00 | Repository and development environment | 5% | 5% | Completed |
| M01 | LLM fundamentals | 9% | 14% | Completed |
| M02 | LLM application development | 9% | 23% | Learning |
| M03 | Function calling and operational integrations | 9% | 32% | Not Started |
| M04 | Agentic AI and asynchronous investigations | 14% | 46% | Not Started |
| M05 | Embeddings, vector search, and RAG | 14% | 60% | Not Started |
| M06 | Model Context Protocol | 8% | 68% | Not Started |
| M07 | AI evaluations and benchmarking | 8% | 76% | Not Started |
| M08 | AI security, observability, and cost optimization | 8% | 84% | Not Started |
| M09 | Production deployment | 8% | 92% | Not Started |
| M10 | Final validation and portfolio release | 8% | 100% | Not Started |

**Update rule:** When a milestone is marked Completed, set **Overall completion** to that milestone’s **Cumulative after completion** value. Keep the weight column unchanged.

Weights roughly reflect roadmap effort (setup lighter; multi-week AI milestones heavier). Same markers appear in `docs/roadmap.md` §3.

## 3. Milestone Tracker

| ID | Milestone | Target Version | Status |
|---|---|---|---|
| M00 | Repository and development environment | — | Completed |
| M01 | LLM fundamentals | v0.1 | Completed |
| M02 | LLM application development | v0.2 | Learning |
| M03 | Function calling and operational integrations | v0.3 | Not Started |
| M04 | Agentic AI and asynchronous investigations | v0.4 | Not Started |
| M05 | Embeddings, vector search, and RAG | v0.5 | Not Started |
| M06 | Model Context Protocol | v0.6 | Not Started |
| M07 | AI evaluations and benchmarking | v0.7 | Not Started |
| M08 | AI security, observability, and cost optimization | v0.8 | Not Started |
| M09 | Production deployment | v0.9 | Not Started |
| M10 | Final validation and portfolio release | v1.0 | Not Started |

**Milestones:** 2 of 11 completed (M00, M01).

Refer to `docs/roadmap.md` for the prerequisites, development tasks, deliverables, and completion criteria of each milestone.

## 4. Active Milestone

### M02 — LLM Application Development

**Status:** Learning

### Learning Objectives (from roadmap)

Integrate LLMs into reliable apps: structured outputs, validation, provider abstraction, then v0.2 Structured Incident Analyzer (FastAPI + Postgres + React).

### Next Action

Brief then build M02 Exercise 3 — Handle invalid or incomplete model responses (driver mode).

## 5. Active Learning Tracker

This section tracks the theoretical concepts associated with the current milestone.

Use the following learning statuses:

- Not Started
- Learning
- Practicing
- Understood
- Needs Revision

| Concept | Status | Verification |
|---|---|---|
| Model provider APIs and SDKs | Understood | Q&A 2026-12-12; clarified SDK vs app/cross-provider adapter |
| System and user messages | Understood | Q&A 2026-12-12 — system=rules/persona/format; user=incident evidence |
| Instruction hierarchy | Understood | Re-verified 2026-12-13 — system wins; untrusted evidence; prompt injection = override instructions |
| Prompt engineering | Understood | Q&A 2026-12-12 — goals/constraints/shape; version for quality |
| Zero-shot prompting | Understood | Q&A 2026-12-12 — 0 examples; system message still allowed; cheaper tokens |
| Few-shot prompting | Understood | Q&A 2026-12-12 — examples cost tokens; prefer good exemplars; role placement clarified |
| Prompt templates | Understood | Re-verified 2026-12-13 — fixed rules/shape + variable inputs; shareable; required slots |
| Context engineering | Understood | Q&A 2026-12-13 — prompt=how; context=what/budget; filter+time-window tactics |
| Structured model outputs | Understood | Re-verified 2026-12-13 — machine-usable; valid shape ≠ true facts; still need validation |
| JSON Schema | Understood | Q&A gate 2026-12-13 — required/types/enums; additionalProperties false; linked to Pydantic extra=forbid |
| Output validation | Understood | Q&A gate 2026-12-13 — re-validate shape; fail closed (error, no raw-as-success); retries noted |
| Streaming responses | Understood | Q&A gate 2026-12-13 — progressive chunks; incomplete JSON hard to validate; v0.2 often wait-for-full |
| API rate limits | Understood | Q&A gate 2026-12-13 — quotas; 429; backoff/queue/fail gracefully not hammer |
| Request timeouts | Understood | Q&A 2026-12-14 — client deadline; finite despite slow inference; fail partial + retry/ack |
| Retry strategies | Understood | Q&A 2026-12-14 — retry 429/timeout with backoff; not 401/400; fail closed after max |
| Model-provider errors | Understood | Q&A 2026-12-14 — taxonomy for retry; 500 vs 200+bad JSON layers |
| Token usage tracking | Understood | Q&A 2026-12-14 — input+output; retries count; prefer usage_metadata over len//4 |
| Cost calculation | Understood | Q&A 2026-12-14 — separate in/out rates; rates in config; sum retries |
| Prompt versioning | Understood | Q&A 2026-12-14 — version to compare quality/cost; rollback; retain history |
| Model provider abstraction | Understood | Q&A 2026-12-14 — adapter owns inference/usage/errors; FakeProvider for tests; swap providers |

M01 concept history is preserved under Completed Milestone History (M01).

A concept should only be marked as understood when the developer can explain it or demonstrate its practical application.

Replace or extend this table when beginning a new milestone. Preserve previous learning records in the milestone history.

## 6. Practical Exercise Tracker

| Exercise | Milestone | Status | Location |
|---|---|---|---|
| Configure the repository development environment | M00 | Completed | Repository root |
| Place Cursor rules at project root | M00 | Completed | `.cursor/rules/project.mdc` |
| Safe environment variable handling | M00 | Completed | `.env.example` |
| Execute the first automated Python test | M00 | Completed | `tests/test_smoke.py` |
| Pre-commit hooks (Ruff + Pyright on commit; pytest on push) | M00 polish | Completed | `.pre-commit-config.yaml` |
| Document local development toolchain | M00 polish | Completed | `docs/development.md` |
| Send a basic LLM request from Python | M01 | Completed | `learning/exercises/1-api-calling/1-basic.py` |
| Experiment with prompts and sampling | M01 | Completed | `learning/exercises/1-api-calling/2-hallucinations.py` — temp>0 varies across runs; temp=0 stable |
| Measure tokens; observe hallucinations / truncated context | M01 | Completed | `1-basic.py` (usage); `2-hallucinations.py` — abstain when missing; small `num_ctx` drops whole log message |
| Learning-grade AI log summarizer CLI | M01 | Completed | `learning/exercises/2-log-summarizer/main.py` + fixture `log` |
| Generate structured JSON responses | M02 | Completed | `learning/exercises/3-structured-response/1-generate-structured-json.py` — PARSE OK; keys severity/description/status |
| Validate responses using Pydantic | M02 | Completed | `learning/exercises/3-structured-response/2-validate-with-pydantic.py` — happy path, fail-closed locals, ambiguous severity |
| Handle invalid/incomplete model responses | M02 | Not Started | — |
| Compare different prompt structures | M02 | Not Started | — |
| Experiment with streaming | M02 | Not Started | — |
| Simulate model API failures | M02 | Not Started | — |
| Measure request latency and token consumption | M02 | Not Started | — |
| Implement a small model provider wrapper | M02 | Not Started | — |

For every practical exercise, record:

- Objective.
- Associated theoretical concepts.
- Implementation location.
- Verified outcome.
- Important observations.
- Remaining questions.

## 7. Implemented Features

No application functionality has been verified yet.

As development progresses, maintain the following information:

| Feature | Milestone | Implementation Location | Verification Status |
|---|---|---|---|
| AI log summarizer (learning-grade CLI) | M01 / v0.1 | `learning/exercises/2-log-summarizer/` | Manual run verified (structured sections + size gate) |

Do not list proposed functionality as implemented functionality.

## 8. Testing and Verification

Record meaningful verification activities.

| Date | Component | Test or Verification | Result |
|---|---|---|---|
| 2026-12-08 | M01 learning log summarizer (final) | Re-run with structured `SYSTEM_PROMPT` + `LOG_MAX_TOKENS = NUM_CTX - 3000` | Four sections present (Error summary, Affected components, Possible explanations, Missing information); hypotheses grounded; gaps called out |
| 2026-12-08 | M01 learning log summarizer | Manual `uv run main.py …/log` and oversized `log copy` | Summary printed (AccessDenied / DLQ / queue backlog); oversized → refuse (~36367 tokens) |
| 2026-12-08 | M01 hallucinations / context / sampling | Manual runs of `2-hallucinations.py` (Ollama `qwen3:8b`) | Missing-fact → “not found”; small `num_ctx` drops entire log message; higher temp → different answers each run; temp=0 steadier |
| 2026-12-08 | M01 basic API call | Manual run of `learning/exercises/1-api-calling/1-basic.py` against local Ollama (`qwen3:8b`) | Multi-turn chat works; Rich Markdown output; `usage_metadata` printed per turn; exit before append |
| 2026-12-05 | Pre-commit | `uv run pre-commit run --all-files` | ruff, ruff-format, pyright all Passed |
| 2026-12-05 | Pre-push | `uv run pre-commit run --all-files --hook-stage pre-push` | pytest Passed (`uv run pytest`) |
| 2026-12-05 | Repository layout | Compared filesystem to M00 deliverables | Docs and `.gitignore` present; Python env missing |
| 2026-12-05 | Git | `git status` / work-tree check | Repo initialized; some M00 files still untracked |
| 2026-12-05 | Cursor rules | Verified `.cursor/rules/project.mdc` at project root | Present; `alwaysApply: true`; `docs/.cursor` removed |
| 2026-12-05 | Env files | `git check-ignore` + `git status` for `.env` / `.env.example` | `.env` ignored; `.env.example` shows as untracked (trackable) |
| 2026-12-05 | ADR template | Inspected `docs/decisions/0000-template.md` | Complete template present; no formal ADRs yet |
| 2026-12-05 | Ruff | `uv run ruff check .` and `ruff format` | All checks passed; files formatted |
| 2026-12-05 | Pytest | `uv run pytest -v` | 2 passed (`test_python_version`, `test_main_runs`) |
| 2026-12-05 | M00 criteria | Reviewed against `docs/roadmap.md` | All completion criteria satisfied |

Verification may include:

- Unit tests.
- Integration tests.
- End-to-end tests.
- Manual functional verification.
- AI evaluations.
- Security tests.
- Performance measurements.
- Failure recovery tests.
- Deployment smoke tests.

Never record a successful result unless the corresponding verification has been performed.

## 9. Architecture Decisions

Significant architectural decisions must be documented in `docs/decisions/`.

Maintain an index of recorded decisions.

| ADR | Decision | Status |
|---|---|---|
| [0001](decisions/0001-python-toolchain.md) | Python 3.12 + uv for dependency/venv management | Accepted |

Proposed architectural decisions described in `docs/architecture.md` should be converted into formal ADRs when they are discussed and accepted.

## 10. Blockers and Open Questions

| ID | Description | Impact | Status | Next Action |
|---|---|---|---|---|
| — | No known blockers | — | — | — |

Record:

- Technical blockers.
- Unresolved architectural decisions.
- Concepts requiring further study.
- External dependencies.
- Resource and budget constraints.
- Implementation uncertainties.

Remove resolved blockers from the active list and preserve their resolution in the relevant development session record.

## 11. Deferred Work

Maintain a list of useful improvements that are intentionally postponed.

| Task | Reason for Deferral | Revisit During |
|---|---|---|
| Install agent orchestration framework | Learn native LLM integration and tool calling first | M04 |
| Configure RabbitMQ and Celery | Not required for initial LLM exercises | M04 |
| Introduce pgvector | Learn embeddings and retrieval first | M05 |
| Implement MCP integrations | Understand native tool calling first | M06 |
| Configure comprehensive AI observability | Introduce after core investigation workflow | M08 |
| Provision cloud infrastructure | Avoid unnecessary expenditure during local development | M09 |
| Introduce multiple agents | Requires demonstrated benefit over a single agent | After evaluation |

Deferred work must not interrupt the current milestone unless a dependency or requirement changes.

## 12. Development Session Log

Maintain a concise chronological record of meaningful development sessions.

### Session — 2026-12-16 (M02 Exercise 2)

**Date:** 2026-12-16

**Milestone:** M02 — LLM Application Development

**Session objective:** Build Exercise 2 — Pydantic validation; require learning-objective headers on exercise files.

**Concepts learned / applied:** Schema validation vs `json.loads`; fail closed; validation ≠ grounding (ambiguous severity).

**Practical exercises completed:** Validate responses using Pydantic.

**Implementation completed:** `2-validate-with-pydantic.py`; exercise docstring standard; README objectives table.

**Files created or modified:** `2-validate-with-pydantic.py`; `1-generate-structured-json.py` header; `README.md`; `collaboration.mdc`; `docs/progress.md`.

**Tests executed and verified results:** Happy path → `Incident`; 4 local bad payloads fail closed; ambiguous "unknown" severity still accepted as `high`.

**Architectural decisions:** Exercise scripts must lead with Learning objective / In this file / Out of scope.

**Remaining questions or blockers:** None.

**Next development action:** Brief + build Exercise 3 — Handle invalid/incomplete responses.

### Session — 2026-12-16 (M02 Exercise 1 rebuilt)

**Date:** 2026-12-16

**Milestone:** M02 — LLM Application Development

**Session objective:** Confirm Ollama for labs; rebuild Exercise 1 after clearing prior exercise code; driver-mode briefing cadence.

**Concepts learned / applied:** Structured JSON via prompt (no schema validator yet); `json.loads` = syntax only.

**Practical exercises completed:** Generate structured JSON responses.

**Implementation completed:** `learning/exercises/3-structured-response/1-generate-structured-json.py` + package `pyproject.toml`.

**Files created or modified:** exercise package files; `.cursor/rules/collaboration.mdc` (exercise briefing cadence); `docs/progress.md`.

**Tests executed and verified results:** Manual run → PARSE OK; keys `description`, `severity`, `status`; severity `high`, status `open`.

**Architectural decisions:** Stay on local Ollama for M02 learning exercises.

**Remaining questions or blockers:** None.

**Next development action:** Brief + build Exercise 2 — Validate responses using Pydantic.

### Session — 2026-12-16 (M02 driver mode + earlier exercise drafts)

**Date:** 2026-12-16

**Milestone:** M02 — LLM Application Development

**Session objective:** Adopt agent-driver collaboration; earlier structured-output drafts (later cleared by developer).

**Concepts learned / applied:** Driver mode; exercise briefing before build.

**Practical exercises completed:** Superseded — developer removed prior exercise code; restarted from Exercise 1.

**Implementation completed:** Collaboration rules; drafts removed.

**Files created or modified:** `.cursor/rules/collaboration.mdc`; `AGENTS.md` / `project.mdc`.

**Tests executed and verified results:** N/A for cleared drafts.

**Architectural decisions:** Collaboration default = agent drives with checkpoints.

**Remaining questions or blockers:** None.

**Next development action:** Exercise 1 rebuild (completed in following session entry).

### Session — 2026-12-14 (M02 resume: Concept 14 timeouts)

**Date:** 2026-12-14

**Milestone:** M02 — LLM Application Development

**Session objective:** Resume M02 theory at Concept 14 — Request timeouts.

**Concepts learned / applied:** Concepts 1–20 Understood (M02 theoretical prerequisites complete).

**Practical exercises completed:** None yet.

**Implementation completed:** None (learning only).

**Files created or modified:** `docs/progress.md` (Concept 20 → Understood; next action → learning exercises).

**Tests executed and verified results:** N/A

**Architectural decisions:** None.

**Remaining questions or blockers:** None.

**Next development action:** First M02 learning exercise — generate structured JSON (then Pydantic validation).

### Session — 2026-12-12 (M02 resume: Concept 1 teach + check)

**Date:** 2026-12-12

**Milestone:** M02 — LLM Application Development

**Session objective:** Resume M02; teach Concept 1 — Model provider APIs and SDKs; verify understanding before Concept 2.

**Concepts learned / applied:** Concepts 1–13 Understood (through API rate limits) after teach + self-study Q&A gate on 2026-12-13. Remaining theory: timeouts, retries, provider errors, token usage, cost, prompt versioning, provider abstraction.

**Practical exercises completed:** None yet.

**Implementation completed:** None (learning only).

**Files created or modified:** `docs/progress.md` (concepts 10–13 → Understood; next action updated).

**Tests executed and verified results:** N/A (oral verification gate).

**Architectural decisions:** None.

**Remaining questions or blockers:** None.

**Next development action:** Concept 14 — Request timeouts (teach or self-study + check).

### Session — 2026-12-09 (M02 start: Concept 1)

**Date:** 2026-12-09

**Milestone:** M02 — LLM Application Development

**Session objective:** Open M02; begin Concept 1 — Model provider APIs and SDKs.

**Concepts learned / applied:** In progress — Model provider APIs and SDKs.

**Practical exercises completed:** None yet.

**Implementation completed:** None (learning only).

**Files created or modified:** `docs/progress.md` (M02 → Learning; M02 concept tracker initialized).

**Tests executed and verified results:** N/A

**Architectural decisions:** None.

**Remaining questions or blockers:** None.

**Next development action:** Confirm Concept 1 understanding; then Concept 2 — System and user messages.

### Session — 2026-12-08 (M01 complete: learning log summarizer)

**Date:** 2026-12-08

**Milestone:** M01 — LLM Fundamentals

**Session objective:** Finish and verify the learning-grade v0.1 log summarizer; close M01.

**Concepts learned / applied:** Reserved output budget in context window (`LOG_MAX_TOKENS`); structured system prompts for reproducible report shape; grounding + missing-information sections.

**Practical exercises completed:** Learning-grade AI log summarizer CLI.

**Implementation completed:** `learning/exercises/2-log-summarizer/main.py` (CLI, token gate, structured prompt); synthetic fixture `log`.

**Files created or modified:** `learning/exercises/2-log-summarizer/*`, `docs/progress.md`.

**Tests executed and verified results:** Manual runs show four required sections; size gate rejects oversized input; argv `< 2` guard in place.

**Architectural decisions:** M01 v0.1 remains under `learning/` only (not production package).

**Remaining questions or blockers:** None.

**Next development action:** Begin M02 — LLM Application Development (prerequisites first).

### Session — 2026-12-08 (M01 practical: hallucination / context / sampling verified)

**Date:** 2026-12-08

**Milestone:** M01 — LLM Fundamentals

**Session objective:** Complete remaining M01 practical observations before v0.1 summarizer design.

**Concepts learned / applied:** Abstention vs hallucination when evidence missing; context window as hard capacity (oversized log message dropped); temperature controls sampling variability / nondeterminism.

**Practical exercises completed:** Prompts/sampling; hallucinations and truncated context (plus earlier basic API + tokens).

**Implementation completed:** None (learning only).

**Files created or modified:** `learning/exercises/1-api-calling/2-hallucinations.py` (developer), `docs/progress.md`.

**Tests executed and verified results:** Developer-verified: missing fact → not found; small `num_ctx` → log message unavailable; temp>0 → divergent answers; temp=0 → stable.

**Architectural decisions:** None new.

**Remaining questions or blockers:** None.

**Next development action:** Requirements analysis and design for the v0.1 AI log summarizer (still M01; no agent frameworks).

### Session — 2026-12-08 (M01 practical: hallucination / context lab started)

**Date:** 2026-12-08

**Milestone:** M01 — LLM Fundamentals

**Session objective:** Orient after basic API calling; continue hallucination and context-window experiments.

**Concepts learned / applied:** Temperature tuning, manual context window (`num_ctx`), grounding answers in a provided incident log via LangChain + local Ollama.

**Practical exercises completed:** Basic LLM API calling confirmed done. Hallucination/truncated-context lab started.

**Implementation completed:** None (learning exercise only).

**Files created or modified:** `learning/exercises/1-api-calling/2-hallucinations.py` (developer), `docs/progress.md`.

**Tests executed and verified results:** Manual runs against local Ollama with a log file; diagnosis prompts tried with adjusted temperature and large `num_ctx`.

**Architectural decisions:** None new.

**Remaining questions or blockers:** None (superseded by verification session above).

**Next development action:** Probe missing facts / small `num_ctx` / temperature variance.

### Session — 2026-12-08 (M01 practical: basic API call)

**Date:** 2026-12-08

**Milestone:** M01 — LLM Fundamentals

**Session objective:** Complete first LLM API practical exercise and record progress.

**Concepts learned / applied:** Local model inference (Ollama), chat message history, temperature=0, token usage metadata, multi-turn context accumulation.

**Practical exercises completed:** Send a basic LLM request from Python (with Rich console UI and exit handling). Token consumption measured via `response.usage_metadata` each turn.

**Implementation completed:** None (learning exercise only; not production app code).

**Files created or modified:** `learning/exercises/1-api-calling/1-basic.py`, `learning/exercises/1-api-calling/pyproject.toml` (LangChain Ollama + Rich; uv workspace member), `docs/progress.md`.

**Tests executed and verified results:** Manual interactive verification against Ollama at `http://localhost:11434` with model `qwen3:8b`.

**Architectural decisions:** Used local Ollama for M01 labs (no hosted API key required). LangChain used for the learning script; raw provider SDK still useful later for understanding the request/response contract without a framework.

**Remaining questions or blockers:** None. Hallucination and truncated-context observation still outstanding as part of the same tracker row.

**Next development action:** Experiment with prompts and sampling; then observe hallucinations and incomplete/truncated context.

### Session — 2026-12-05 (M01 theory verified → practicing)

**Date:** 2026-12-05

**Milestone:** M01 — LLM Fundamentals

**Session objective:** Batch-verify concepts 17–24 after external study; gate progress to practical exercises.

**Concepts learned:** Context windows, temperature/sampling, nondeterminism, hallucinations, reasoning vs simpler cases, hosted vs local, API call shape, token pricing — verified via Q&A.

**Practical exercises completed:** None yet.

**Implementation completed:** None.

**Files created or modified:** `docs/progress.md` (theory complete; status → Practicing).

**Tests executed and verified results:** N/A (oral verification).

**Architectural decisions:** None.

**Remaining questions or blockers:** Minor clarifications on reasoning-model product distinction and API response metadata (usage) — not blocking labs.

**Next development action:** First `learning/` exercise — basic LLM API call from Python.

### Session — 2026-12-05 (M01 learning: concepts 1–16)

**Date:** 2026-12-05

**Milestone:** M01 — LLM Fundamentals

**Session objective:** Teach M01 theoretical prerequisites through autoregressive generation.

**Concepts learned:** AI, ML, deep learning, generative AI, foundation models, LLMs, NLP, tokens, embeddings (conceptual), neural nets (conceptual), transformers, attention, pretraining, post-training, inference, autoregressive generation. Clarified parameters ≠ vocabulary.

**Practical exercises completed:** None yet (theory-first).

**Implementation completed:** None (no LLM API work yet).

**Files created or modified:** `docs/progress.md` (status → Learning; learning tracker through concept 16).

**Tests executed and verified results:** N/A

**Architectural decisions:** None.

**Remaining questions or blockers:** None.

**Next development action:** Resume at **concept 17 — Context windows**.

### Session — 2026-12-05 (pre-commit + development docs)

**Date:** 2026-12-05

**Milestone:** M00 polish (before M01 learning)

**Session objective:** Review developer-added pre-commit setup; document the local toolchain.

**Concepts learned:** Pre-commit config must be named `.pre-commit-config.yaml`; hook pin should match local Ruff version.

**Practical exercises completed:** Pre-commit hooks verified; `docs/development.md` written.

**Implementation completed:** Renamed config to `.pre-commit-config.yaml`; aligned Ruff hook to `v0.17.6`; added `[tool.pyright]`; documented toolchain.

**Files created or modified:** `.pre-commit-config.yaml`, `pyproject.toml`, `docs/development.md`, `README.md`, `AGENTS.md`, `docs/progress.md`, `uv.lock`

**Tests executed and verified results:** `uv run pre-commit run --all-files` → ruff, ruff-format, pyright Passed.

**Architectural decisions:** None new.

**Remaining questions or blockers:** None.

**Next development action:** Begin M01 — first foundational AI concept (before any LLM API calls).

### Session — 2026-12-05 (tooling + M00 complete)

**Date:** 2026-12-05

**Milestone:** M00 — Repository and Development Environment

**Session objective:** Add ruff/pytest, smoke tests, verify M00 completion criteria.

**Concepts learned:** N/A (familiar tooling).

**Practical exercises completed:** Dev deps installed; smoke tests passed.

**Implementation completed:** ruff + pytest configured in `pyproject.toml`; `tests/test_smoke.py`.

**Files created or modified:** `pyproject.toml`, `uv.lock`, `tests/test_smoke.py`, `docs/progress.md`

**Tests executed and verified results:** `uv run ruff check .` passed; `uv run pytest -v` → 2 passed.

**Architectural decisions:** None new (toolchain already ADR-0001).

**Remaining questions or blockers:** None. M00 marked Completed.

**Next development action:** Begin M01 — first foundational AI concept (before any LLM API calls).

### Session — 2026-12-05 (Python toolchain)

**Date:** 2026-12-05

**Milestone:** M00 — Repository and Development Environment

**Session objective:** Accept Python 3.12 + uv; initialize project and virtual environment.

**Concepts learned:** N/A (familiar toolchain choice).

**Practical exercises completed:** `uv init`, `uv venv`, `uv sync`; verified Python 3.12.13 in `.venv`.

**Implementation completed:** ADR-0001; `pyproject.toml`; `.python-version`; `uv.lock`; `.venv`; `learning/`.

**Files created or modified:** `docs/decisions/0001-python-toolchain.md`, `pyproject.toml`, `.python-version`, `uv.lock`, `main.py`, `learning/README.md`, `docs/progress.md`

**Tests executed and verified results:** `.venv/bin/python --version` → 3.12.13; `.venv/` ignored by Git.

**Architectural decisions:** ADR-0001 accepted (Python 3.12 + uv).

**Remaining questions or blockers:** None.

**Next development action:** Configure formatting, linting, and a basic automated test.

### Session — 2026-12-05 (env + ADR)

**Date:** 2026-12-05

**Milestone:** M00 — Repository and Development Environment

**Session objective:** Add `.env.example`, verify Git ignore rules, review ADR template, begin Python tooling selection.

**Concepts learned:** ADR template structure confirmed; secure env handling verified in repo.

**Practical exercises completed:** Created `.env.example`; verified `.env` ignored and `.env.example` trackable.

**Implementation completed:** `.env.example` with APP_ENV, LOG_LEVEL, LLM_PROVIDER, LLM_API_KEY, LLM_MODEL.

**Files created or modified:** `.env.example`, `docs/progress.md`

**Tests executed and verified results:** `git status` shows `.env.example` as untracked; `.env` ignored by `.gitignore`.

**Architectural decisions:** None yet; Python tooling decision pending.

**Remaining questions or blockers:** Python version and dependency manager selection.

**Next development action:** Choose Python version and dependency manager.

### Session — 2026-12-05 (continued)

**Date:** 2026-12-05

**Milestone:** M00 — Repository and Development Environment

**Session objective:** Verify Cursor rules relocation; continue M00 setup.

**Concepts learned:** Developer confirmed understanding of AGENTS.md vs Cursor rules.

**Practical exercises completed:** Cursor rules moved to project root by developer.

**Implementation completed:** Progress tracker updated. Verified `.cursor/rules/project.mdc` with `alwaysApply: true`.

**Files created or modified:** `docs/progress.md`; developer moved `.cursor/` to repo root

**Tests executed and verified results:** Filesystem verification of Cursor rules path.

**Architectural decisions:** None.

**Remaining questions or blockers:** Python tooling not yet selected.

**Next development action:** Safe environment-variable handling (`.env.example`).

### Session — 2026-12-05

**Date:** 2026-12-05

**Milestone:** M00 — Repository and Development Environment

**Session objective:** Orient to project docs, verify repository against M00, update progress, identify next actionable step.

**Concepts learned:** Session focused on verification; Cursor rules location identified as the immediate learning topic.

**Practical exercises completed:** None (discussion-first).

**Implementation completed:** Updated `docs/progress.md` to match verified repository state. No application code or tooling installed.

**Files created or modified:** `docs/progress.md`

**Tests executed and verified results:** Filesystem and Git inspection only; no automated tests.

**Architectural decisions:** None.

**Remaining questions or blockers:** Cursor rules path incorrect; Python tooling not yet selected.

**Next development action:** Teach Cursor project rules, then place rules at `.cursor/rules/` with developer approval.

### Session Template

**Date:**

**Milestone:**

**Session objective:**

**Concepts learned:**

**Practical exercises completed:**

**Implementation completed:**

**Files created or modified:**

**Tests executed and verified results:**

**Architectural decisions:**

**Remaining questions or blockers:**

**Next development action:**

Only record actual activities and verified outcomes.

Avoid duplicating detailed documentation or source code within session records.

## 13. Completed Milestone History

### M00 — Repository and Development Environment

**Milestone ID:** M00

**Milestone name:** Repository and Development Environment

**Start date:** 2026-12-05

**Completion date:** 2026-12-05

**Version:** —

**Learning objectives achieved:**

- Repository organization, AGENTS.md, Cursor rules, secure env config, ADR format.

**Practical exercises completed:**

- Cursor rules at project root; `.env.example`; Python 3.12 + uv project; ruff/pytest; smoke tests.

**Features implemented:**

- No application features (setup only).

**Acceptance criteria satisfied:**

- Repository documentation available.
- Cursor rules apply project methodology (`alwaysApply: true`).
- Python development environment works (3.12.13 via uv/`.venv`).
- Basic automated tests execute successfully (2 passed).
- Credentials and local env files excluded from Git.
- Next milestone identified (M01).

**Tests and evaluation results:**

- `uv run ruff check .` — passed
- `uv run pytest -v` — 2 passed

**Important architectural decisions:**

- ADR-0001: Python 3.12 + uv

**Known limitations:**

- Placeholder `main.py` only; no application package structure yet.

**Relevant commits or documentation:**

- Docs under `docs/`; ADR-0001; `.cursor/rules/project.mdc`; `pyproject.toml`

**Next milestone:** M01 — LLM Fundamentals

### M01 — LLM Fundamentals

**Milestone ID:** M01

**Milestone name:** LLM Fundamentals

**Start date:** 2026-12-05

**Completion date:** 2026-12-08

**Version:** v0.1 (learning-grade)

**Learning objectives achieved:**

- LLM fundamentals through tokens, context windows, temperature, hallucinations, pricing, and API calling.
- Practical observation of abstention, truncated context, and nondeterminism.

**Practical exercises completed:**

- Basic LangChain/Ollama chat + token usage.
- Hallucination / truncated-context / sampling labs.
- Learning-grade log summarizer CLI with size gate and structured report.

**Features implemented:**

- AI log summarizer under `learning/exercises/2-log-summarizer/` (not production package).

**Acceptance criteria satisfied:**

- Developer can explain LLM generation, tokens/context, hallucinations, and token pricing.
- Independent LLM calls from Python.
- Working log summarizer with summary, components, explanations, and missing information.

**Tests and evaluation results:**

- Manual structured-output runs on synthetic `log`.
- Oversized input refused via `LOG_MAX_TOKENS = NUM_CTX - GENERATED_SUMMARY_MAX_TOKENS`.

**Important architectural decisions:**

- M01 deliverable stays in `learning/` only.

**Known limitations:**

- Token estimate is `len//4` (approximate).
- No production packaging, persistence, or structured-output validation yet (M02+).

**Relevant commits or documentation:**

- `learning/exercises/1-api-calling/`, `learning/exercises/2-log-summarizer/`, `docs/progress.md`

**Next milestone:** M02 — LLM Application Development

### Milestone Completion Template

**Milestone ID:**

**Milestone name:**

**Start date:**

**Completion date:**

**Version:**

**Learning objectives achieved:**

**Practical exercises completed:**

**Features implemented:**

**Acceptance criteria satisfied:**

**Tests and evaluation results:**

**Important architectural decisions:**

**Known limitations:**

**Relevant commits or documentation:**

**Next milestone:**

Do not remove completed milestone history when transitioning to a new milestone.

## 14. AI-Assisted Development Log

Record significant examples of AI-assisted software engineering that may later be included in the project portfolio.

For each meaningful example, document:

- Engineering problem.
- Context provided to the coding agent.
- AI-assisted workflow used.
- Proposed solution.
- Human review and corrections.
- Verification performed.
- Actual outcome.
- Lessons learned.

Do not record fabricated productivity improvements or expose credentials, confidential information, or private model reasoning.

## 15. Progress Management Rules

### Beginning of a Development Session

The AI agent must:

1. Read AGENTS.md.
2. Read the current roadmap and progress tracker.
3. Identify the active milestone.
4. Review completed and pending tasks.
5. Inspect relevant repository files.
6. Identify unresolved blockers.
7. Explain the next actionable step to the developer.

### During a Development Session

The AI agent must:

- Stay within the active milestone.
- Follow the prerequisite-first learning methodology.
- Maintain accurate task statuses.
- Record significant architectural decisions.
- Identify new blockers.
- Avoid prematurely implementing future milestones.

### End of a Development Session

The AI agent must:

1. Update completed tasks.
2. Update learning progress.
3. Record implemented functionality.
4. Record actual test results.
5. Update blockers and pending work.
6. Add a concise session record.
7. Identify the next concrete development action.

### Milestone Transition

Before transitioning to another milestone:

- Review every acceptance criterion in docs/roadmap.md.
- Verify implemented functionality.
- Verify relevant tests.
- Confirm the developer understands the required concepts.
- Record the completed milestone summary.
- Update the milestone tracker.
- Set **Overall completion** to the completed milestone’s cumulative % from the weight table.
- Initialize the next milestone's learning and task checklist.

Do not transition solely because implementation code has been generated.

## 16. Status Definitions

| Status | Meaning |
|---|---|
| Not Started | Work has not begun |
| Learning | Studying required theoretical concepts |
| Designing | Defining requirements and component design |
| Implementing | Writing or integrating functionality |
| Testing | Verifying functionality and acceptance criteria |
| Blocked | Progress depends on resolving an issue |
| Completed | All completion criteria have been verified |

## 17. Source of Truth

- `docs/requirements.md` defines what the product must do.
- `docs/architecture.md` defines how the system is designed.
- `docs/roadmap.md` defines the development sequence and learning objectives.
- `docs/progress.md` defines the actual current development state.
- `docs/decisions/` records significant architectural decisions.

Keep these documents consistent whenever requirements or architectural decisions change.
