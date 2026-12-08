# M01 learning exercise: one-shot AI log summarizer CLI (not production code).
#
# Purpose:
# * Take a log file path from the command line and summarize it with a local LLM.
# * Practice grounding: instruct the model to use only the log and note gaps.
#
# Objectives:
# * Build a non-interactive CLI (path in → structured report out).
# * Enforce a context budget: refuse logs that exceed LOG_MAX_TOKENS
#   (NUM_CTX minus reserved output tokens) before calling the model.
# * Ask for a fixed report shape: error summary, affected components,
#   possible explanations, and missing information.
# * Prefer low temperature for steadier investigation-style output.
#
# Run: uv run main.py path/to/log

import sys
from pathlib import Path

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama
from rich.console import Console
from rich.markdown import Markdown

AI_MODEL = "qwen3:8b"
API_ENDPOINT_URL = "http://localhost:11434"
TEMPERATURE = 0.3
REASONING = False
NUM_CTX = 30000
GENERATED_SUMMARY_MAX_TOKENS = 3000
LOG_MAX_TOKENS = NUM_CTX - GENERATED_SUMMARY_MAX_TOKENS

console = Console()

SYSTEM_PROMPT = """
You summarize application logs for incident investigation.

Use only the provided log content. Do not invent facts. If the log
does not support a claim, say the evidence is insufficient.

Structure your reply with these exact sections:

## Error summary
Brief overview of what went wrong and the timeline of key events.

## Affected components
Services, components, queues, or dependencies that show errors or impact.

## Possible explanations
Plausible causes grounded in the log. Label each as a hypothesis.

## Missing information
What is not in the log but would be needed to confirm root cause.
"""


def load_log_file(path: str) -> str:
    path_obj = Path(path)
    if not path_obj.exists():
        print(f"Log file not found: {path}")
        sys.exit(1)
    if not path_obj.is_file():
        print(f"Log file is not a file: {path}")
        sys.exit(1)
    return path_obj.read_text()


def estimate_message_tokens(message: str) -> int:
    return max(1, len(message)) // 4


if len(sys.argv) < 2:
    print("Please provide a log file path as an argument")

    sys.exit(1)


def summarize():
    log_message = load_log_file(sys.argv[1])
    logs_tokens = estimate_message_tokens(log_message)

    if logs_tokens > LOG_MAX_TOKENS:
        print(f"Log file is too large to summarize. It has {logs_tokens} tokens.")
        sys.exit(1)

    model = ChatOllama(
        model=AI_MODEL,
        base_url=API_ENDPOINT_URL,
        temperature=TEMPERATURE,
        reasoning=REASONING,
        num_ctx=NUM_CTX,
    )

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=log_message),
    ]

    response = model.invoke(messages)
    console.print(Markdown(str(response.content)))


if __name__ == "__main__":
    summarize()
