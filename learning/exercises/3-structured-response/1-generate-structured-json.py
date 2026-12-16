"""Exercise 1 — Generate structured JSON responses.

Learning objective:
    Get a local LLM to return machine-usable JSON with a fixed shape
    (severity, description, status), not free-form prose. Understand that
    json.loads only checks syntax — not schema correctness.

In this file:
    - Prompt the model for JSON only (no Pydantic, no with_structured_output)
    - Print the raw string response
    - Attempt json.loads and report PARSE OK / PARSE FAIL

Out of scope:
    - Schema validation (Exercise 2)
    - Retries / abstain (Exercise 3)
"""

from __future__ import annotations

import json

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

BASE_URL = "http://localhost:11434"
AI_MODEL = "qwen3.5:4b"

LOGS = """
2026-12-15T14:02:11Z ERROR payment-api: upstream timeout checkout-db
2026-12-15T14:02:12Z WARN  payment-api: retry 1/3 POST /v1/charge req-8f3a
2026-12-15T14:02:14Z ERROR payment-api: upstream timeout checkout-db
2026-12-15T14:02:15Z WARN  payment-api: retry 2/3 POST /v1/charge req-8f3a
2026-12-15T14:02:17Z ERROR payment-api: connection refused checkout-db:5432
2026-12-15T14:02:17Z ERROR payment-api: charge failed req-8f3a DependencyUnavailable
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


def main() -> None:
    llm = ChatOllama(
        base_url=BASE_URL,
        model=AI_MODEL,
        temperature=0.0,
        reasoning=False,
    )

    response = llm.invoke(
        [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=f"Logs:\n{LOGS}"),
        ]
    )
    content = response.content
    print("--- raw model output ---")
    print(content)
    print("--- type ---")
    print(type(content))

    print("--- json.loads check ---")
    if not isinstance(content, str):
        print(f"FAIL: expected str, got {type(content)}")
        return
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError as exc:
        print(f"PARSE FAIL: {exc}")
        print("Notice: looks-like-JSON is not guaranteed; validation comes next.")
        return

    print("PARSE OK")
    print(f"keys={sorted(parsed.keys()) if isinstance(parsed, dict) else type(parsed)}")
    print(parsed)


if __name__ == "__main__":
    main()
