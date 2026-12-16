"""Exercise 2 — Validate responses using Pydantic.

Learning objective:
    Treat LLM output as untrusted input. json.loads only checks syntax;
    Pydantic checks required fields, types, and allowed enum values.
    Accept only a validated model instance — fail closed otherwise.

In this file:
    - Define an Incident BaseModel as the app contract
    - Happy path: raw LLM JSON → Incident.model_validate_json
    - Fail closed: local bad payloads that must raise ValidationError
    - Ambiguous evidence: severity "unknown" in the prompt may still
      coerce into an allowed enum (schema OK ≠ evidence clear)

Out of scope:
    - Repair retries / abstain workflow (Exercise 3)
    - Streaming (Exercise 5)
"""

from __future__ import annotations

from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field, ValidationError

BASE_URL = "http://localhost:11434"
AI_MODEL = "qwen3.5:4b"

CLEAR_LOGS = """
2026-12-15T14:02:11Z ERROR payment-api: upstream timeout checkout-db
2026-12-15T14:02:17Z ERROR payment-api: connection refused checkout-db:5432
2026-12-15T14:02:17Z ERROR payment-api: charge failed DependencyUnavailable
2026-12-15T14:02:18Z INFO  checkout-ui: user-facing 503 on /checkout
""".strip()

SYSTEM_PROMPT = """
You extract incident fields from logs.

Return JSON only. No markdown fences. No prose before or after the JSON.

Required shape:
{
  "severity": "low" | "medium" | "high",
  "description": "string",
  "status": "open" | "closed"
}
""".strip()


class Incident(BaseModel):
    """App contract for a structured incident analysis."""

    description: str = Field(description="Short summary of the incident")
    severity: Literal["low", "medium", "high"]
    status: Literal["open", "closed"]


llm = ChatOllama(
    base_url=BASE_URL,
    model=AI_MODEL,
    temperature=0.0,
    reasoning=False,
)


def accept_incident(incident: Incident) -> None:
    """App boundary: only call with a validated Incident."""
    print(f"  ACCEPTED severity={incident.severity!r} status={incident.status!r}")
    print(f"  description={incident.description!r}")


def check_1_happy_path() -> None:
    print("\n=== 1) Happy path (LLM JSON → model_validate_json) ===")
    raw = llm.invoke(
        [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(
                content=f"Logs:\n{CLEAR_LOGS}\nStatus is open. Severity is high."
            ),
        ]
    )
    content = raw.content
    print(f"  raw type={type(content)}")
    if not isinstance(content, str):
        print("  FAIL CLOSED: content is not a string")
        return
    print(f"  raw={content}")
    try:
        incident = Incident.model_validate_json(content)
    except ValidationError as exc:
        print(f"  FAIL CLOSED: {exc.error_count()} validation error(s)")
        return
    print(f"  validated type={type(incident)}")
    accept_incident(incident)


def check_2_fail_closed_local() -> None:
    print("\n=== 2) Fail closed (local ValidationError — no LLM) ===")
    bad_payloads = {
        "invalid severity enum": (
            '{"description":"db down","severity":"unknown","status":"open"}'
        ),
        "missing required status": ('{"description":"db down","severity":"high"}'),
        "not json at all": "Payment API is down. Severity high.",
        "wrong key names": ('{"summary":"db down","level":"high","state":"open"}'),
    }
    for label, payload in bad_payloads.items():
        try:
            Incident.model_validate_json(payload)
            print(f"  UNEXPECTED SUCCESS for {label!r}")
        except ValidationError as exc:
            print(f"  FAIL CLOSED OK — {label}: {exc.error_count()} error(s)")


def check_3_ambiguous_severity() -> None:
    print("\n=== 3) Ambiguous severity ('unknown' in the user prompt) ===")
    print("  Note: the model may invent an allowed enum so validation still passes.")
    raw = llm.invoke(
        [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(
                content=(
                    "Redis is down. Cache avalanche. Status is open. "
                    "Severity is unknown."
                )
            ),
        ]
    )
    content = raw.content
    if not isinstance(content, str):
        print("  FAIL CLOSED: content is not a string")
        return
    print(f"  raw={content}")
    try:
        incident = Incident.model_validate_json(content)
    except ValidationError as exc:
        print(f"  FAIL CLOSED: {exc.error_count()} validation error(s)")
        return
    accept_incident(incident)
    print("  Observation: schema passed, but evidence never stated low/medium/high.")


def main() -> None:
    check_1_happy_path()
    check_2_fail_closed_local()
    check_3_ambiguous_severity()
    print(
        "\nDone. IncidentLens rule: trust only validated Incident instances, "
        "and remember validation ≠ truthful grounding."
    )


if __name__ == "__main__":
    main()
