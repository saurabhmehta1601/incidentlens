# M02 — Structured response labs

Independent practical exercises for reliable LLM application patterns.
Each script starts with a **Learning objective** docstring for revisit later.

Requires local Ollama (`http://localhost:11434`) and the model named in each script.

```bash
uv run --package 3-structured-response python <script>.py
```

## Exercises

| # | File | Learning objective |
|---|---|---|
| 1 | `1-generate-structured-json.py` | Get JSON-shaped model output; `json.loads` = syntax only. |
| 2 | `2-validate-with-pydantic.py` | Validate with Pydantic; fail closed on bad shape/values. |
| 3 | *(not built yet)* | Handle invalid/incomplete responses: repair retry, then abstain. |
| 4 | *(not built yet)* | Compare prompt structures and their effect on quality/reliability. |
| 5 | *(not built yet)* | Experiment with streaming; why mid-stream JSON is hard to validate. |
| 6 | *(not built yet)* | Simulate API failures (timeouts, 429, 5xx) and handle them. |
| 7 | *(not built yet)* | Measure latency and token consumption. |
| 8 | *(not built yet)* | Small model provider wrapper (app-facing interface). |
